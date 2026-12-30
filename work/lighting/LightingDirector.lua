--[[ LightingDirector (client ModuleScript, roblox-lighting). Started by StarterPlayerScripts.LightingBoot:
    D.start(require(ReplicatedStorage.LightingConfig))

Looks      D.setLook(name, seconds) tweens Lighting, Atmosphere and the LD_* post effects on THIS client
           (lighting changes made by a LocalScript stay local). LightingStyle is never touched here:
           game scripts cannot set it.
Zones      Parts tagged "LightZone" with attribute Look (and optional Priority, Tween): standing inside
           one switches to its look; outside every zone, the default look.
Flicker    Lights (or parts holding lights) tagged with a flicker group's tag run their own pattern:
           "failing" (a burst of 3-8 irregular dips, then a 3-10 s hold), "buzz" (subtle, never
           dark), "dying" (failing bursts closing in, then dead). Full dips are spaced so a light never
           exceeds max_flashes_per_s (default 2.5; WCAG 2.3.1 allows 3) and Player attribute
           ReducedFlash = true (or SettingReducedFlash = true, the roblox-ui settings page's
           name) makes every dip partial. Attribute FlickerSound = "rbxassetid://..."
           on the light plays on each burst (a failing light without a sound is wallpaper).
Blackout   workspace:SetAttribute("LightingBlackout", true) from the server: lights tagged Mains
           pop off in a staggered 0-0.35 s spread, Emergency lights come on, the blackout look
           applies; false brings them back with a stutter.
Flashlight A SpotLight that follows the camera with a small lag (a light glued to the lens reads
           as a screen mask), toggled with config.flashlight.key; optional battery_s; a dim,
           shadowless fill light on the character keeps the floor readable.
Calibrate  D.showCalibration(): three near-black squares and -/+ buttons that shift
           ExposureCompensation by quarter stops (Player attribute LightingOffset).
]]
local Lighting = game:GetService("Lighting")
local TweenService = game:GetService("TweenService")
local CollectionService = game:GetService("CollectionService")
local Players = game:GetService("Players")
local RunService = game:GetService("RunService")
local UIS = game:GetService("UserInputService")

local D = {}
local cfg
local currentLook, zoneLook
local offset = 0
local player = Players.LocalPlayer

local function c3(t) return Color3.fromRGB(t[1], t[2], t[3]) end
local function val(v) if type(v) == "table" then return c3(v) end return v end

local function ensure(class, name)
	local e = name and Lighting:FindFirstChild(name)
	if not e then
		for _, c in ipairs(Lighting:GetChildren()) do
			if c:IsA(class) and (not name or c.Name == name) then e = c break end
		end
	end
	if not e then e = Instance.new(class); if name then e.Name = name end; e.Parent = Lighting end
	return e
end

local function tweenTo(inst, props, t)
	local goal = {}
	for k, v in pairs(props) do
		local x = val(v)
		if type(x) == "boolean" or type(x) == "string" or t <= 0 then
			pcall(function() inst[k] = x end)
		else
			goal[k] = x
		end
	end
	if next(goal) then
		local ok = pcall(function()
			TweenService:Create(inst, TweenInfo.new(t, Enum.EasingStyle.Sine, Enum.EasingDirection.InOut), goal):Play()
		end)
		if not ok then for k, x in pairs(goal) do pcall(function() inst[k] = x end) end end
	end
end

local EFFECTS = {ColorCorrection = "ColorCorrectionEffect", Bloom = "BloomEffect", SunRays = "SunRaysEffect",
	DepthOfField = "DepthOfFieldEffect", Blur = "BlurEffect"}

function D.setLook(name, t)
	local look = cfg and cfg.looks[name]
	if not look then warn("[Lighting] no look " .. tostring(name)); return end
	t = t or cfg.tween or 1
	currentLook = name
	local L = table.clone(look.Lighting or {})
	if L.ExposureCompensation ~= nil then L.ExposureCompensation = math.clamp(L.ExposureCompensation + offset, -5, 5) end
	if L.ClockTime and math.abs(L.ClockTime - Lighting.ClockTime) > 6 then Lighting.ClockTime = L.ClockTime; L.ClockTime = nil end
	tweenTo(Lighting, L, t)
	if look.Atmosphere then tweenTo(ensure("Atmosphere"), look.Atmosphere, t) end
	if look.Sky then tweenTo(ensure("Sky"), look.Sky, 0) end
	for key, class in pairs(EFFECTS) do
		if look[key] then
			local e = ensure(class, "LD_" .. key); e.Enabled = true
			tweenTo(e, look[key], t)
		else
			local e = Lighting:FindFirstChild("LD_" .. key)
			if e then e.Enabled = false end
		end
	end
end

function D.getLook() return currentLook end

function D.setBrightnessOffset(stops)
	offset = math.clamp(stops, -1, 1.5)
	player:SetAttribute("LightingOffset", offset)
	if currentLook then D.setLook(currentLook, 0.2) end
end

------------------------------------------------------------------------------------------ zones
local function zoneAt(pos)
	local best, bp
	for _, z in ipairs(CollectionService:GetTagged("LightZone")) do
		if z:IsA("BasePart") then
			local l = z.CFrame:PointToObjectSpace(pos)
			local h = z.Size / 2
			if math.abs(l.X) <= h.X and math.abs(l.Y) <= h.Y and math.abs(l.Z) <= h.Z then
				local p = z:GetAttribute("Priority") or 0
				if not bp or p > bp then best, bp = z, p end
			end
		end
	end
	return best
end

local function zoneLoop()
	while true do
		task.wait(0.25)
		if workspace:GetAttribute("LightingBlackout") then continue end
		local char = player.Character
		local hrp = char and char:FindFirstChild("HumanoidRootPart")
		local pos = hrp and hrp.Position or workspace.CurrentCamera.CFrame.Position
		local z = zoneAt(pos)
		local want = (z and z:GetAttribute("Look")) or cfg.default_look
		if want ~= zoneLook and cfg.looks[want] then
			zoneLook = want
			D.setLook(want, (z and z:GetAttribute("Tween")) or cfg.tween)
		end
	end
end

---------------------------------------------------------------------------------------- flicker
local function lightsIn(inst)
	if inst:IsA("Light") then return {inst} end
	local out = {}
	for _, d in ipairs(inst:GetDescendants()) do if d:IsA("Light") then table.insert(out, d) end end
	return out
end

local function partOf(light)
	local p = light.Parent
	if p and p:IsA("Attachment") then p = p.Parent end
	return (p and p:IsA("BasePart")) and p or nil
end

local function setLevel(light, level)
	local base = light:GetAttribute("BaseBrightness")
	if not base then base = light.Brightness; light:SetAttribute("BaseBrightness", base) end
	light.Brightness = base * level
	light.Enabled = level > 0.02
	local part = partOf(light)
	if part then
		if part:GetAttribute("LD_NeonLit") == nil then part:SetAttribute("LD_NeonLit", part.Material == Enum.Material.Neon) end
		if part:GetAttribute("LD_NeonLit") then
			part.Material = level < 0.3 and Enum.Material.SmoothPlastic or Enum.Material.Neon
		end
	end
end

local function playSound(light)
	local id = light:GetAttribute("FlickerSound")
	local part = partOf(light)
	if not id or not part then return end
	local s = Instance.new("Sound")
	s.SoundId = id; s.Volume = light:GetAttribute("FlickerVolume") or 0.5
	s.RollOffMaxDistance = 60; s.Parent = part
	s:Play()
	task.delay(4, function() s:Destroy() end)
end

local function burst(light, maxFlashes)
	local reduced = player:GetAttribute("ReducedFlash") == true
		or player:GetAttribute("SettingReducedFlash") == true
	local n = math.random(3, 8)
	local span = 0.5 + math.random() * 1.0
	local minGap = 1 / maxFlashes
	local lastFull = -math.huge
	local t0 = os.clock()
	playSound(light)
	for i = 1, n do
		if light:GetAttribute("LD_Blackout") then return end
		local full = (not reduced) and math.random() < 0.6 and (os.clock() - lastFull) >= minGap
		local level = full and (math.random() * 0.1) or (0.3 + math.random() * 0.3)
		if reduced then level = math.max(level, 0.55) end
		if full then lastFull = os.clock() end
		setLevel(light, level)
		task.wait(0.033 + math.random() * 0.25)
		setLevel(light, 0.85 + math.random() * 0.15)
		task.wait(math.max(0.03, span / n - 0.1))
	end
	setLevel(light, 1)
	return os.clock() - t0
end

local function runFlicker(light, group)
	local pattern = group.pattern or "failing"
	local maxF = math.min(group.max_flashes_per_s or 2.5, 3)
	local bursts = 0
	task.wait(math.random() * 3)                     -- de-sync lights of one room
	while light.Parent do
		if light:GetAttribute("LD_Blackout") then task.wait(0.5); continue end
		if pattern == "buzz" then
			setLevel(light, 0.88 + math.random() * 0.12)
			task.wait(0.05 + math.random() * 0.1)
		else
			local hold = 3 + math.random() * 7
			if pattern == "dying" then hold = math.max(0.6, hold - bursts * 1.2) end
			local t = 0
			while t < hold do
				setLevel(light, 0.96 + math.random() * 0.04)
				local dt = 0.1 + math.random() * 0.2
				task.wait(dt); t += dt
			end
			burst(light, maxF)
			bursts += 1
			if pattern == "dying" and bursts >= (group.bursts or 4) then
				setLevel(light, 0.08); task.wait(0.06); setLevel(light, 0)
				return
			end
		end
	end
end

local running = {}
local function startFlicker(group)
	local function add(inst)
		for _, l in ipairs(lightsIn(inst)) do
			if not running[l] then running[l] = true; task.spawn(runFlicker, l, group) end
		end
	end
	for _, inst in ipairs(CollectionService:GetTagged(group.tag)) do add(inst) end
	CollectionService:GetInstanceAddedSignal(group.tag):Connect(add)
end

--------------------------------------------------------------------------------------- blackout
local function blackout(on)
	local b = cfg.blackout or {}
	for _, inst in ipairs(CollectionService:GetTagged(b.mains_tag or "Mains")) do
		for _, l in ipairs(lightsIn(inst)) do
			task.delay(math.random() * 0.35, function()
				l:SetAttribute("LD_Blackout", on or nil)
				if on then
					setLevel(l, 0.25); task.wait(0.04); setLevel(l, 0)
				else
					setLevel(l, 0.6); task.wait(0.08); setLevel(l, 0.1); task.wait(0.12); setLevel(l, 1)
				end
			end)
		end
	end
	for _, inst in ipairs(CollectionService:GetTagged(b.emergency_tag or "Emergency")) do
		for _, l in ipairs(lightsIn(inst)) do l.Enabled = on end
	end
	local look = b.look or (cfg.looks.blackout and "blackout")
	if on and look then D.setLook(look, 0.15)
	elseif not on then zoneLook = nil end           -- the zone loop re-applies the right look
end

------------------------------------------------------------------------------------- flashlight
local flash, fill
local function setupFlashlight(f)
	local part = Instance.new("Part")
	part.Name = "LD_Flashlight"; part.Anchored = true; part.CanCollide = false; part.CanQuery = false
	part.CanTouch = false; part.Transparency = 1; part.Size = Vector3.new(0.2, 0.2, 0.2); part.Parent = workspace
	local spot = Instance.new("SpotLight")
	spot.Face = Enum.NormalId.Front; spot.Angle = f.angle; spot.Range = math.min(f.range, 120)
	spot.Brightness = f.brightness; spot.Color = c3(f.color); spot.Shadows = f.shadows; spot.Enabled = false
	spot.Parent = part
	flash = {part = part, spot = spot, on = false, battery = f.battery_s or 0, cap = f.battery_s or 0}
	local function toggle()
		if flash.cap > 0 and flash.battery <= 0 then return end
		flash.on = not flash.on; spot.Enabled = flash.on
		player:SetAttribute("FlashlightOn", flash.on)
	end
	D.toggleFlashlight = toggle
	UIS.InputBegan:Connect(function(input, gp)
		if gp then return end
		if input.KeyCode == Enum.KeyCode[f.key or "F"] then toggle() end
	end)
	local lag = math.max(f.lag or 0.25, 0.01)
	RunService.RenderStepped:Connect(function(dt)
		local cam = workspace.CurrentCamera
		local target = cam.CFrame * CFrame.new(0.55, -0.45, -0.2)
		local a = 1 - math.exp(-dt / (lag * 0.25))
		part.CFrame = part.CFrame:Lerp(target, a)
		if flash.cap > 0 then
			if flash.on then
				flash.battery -= dt
				if flash.battery < flash.cap * 0.15 then spot.Brightness = f.brightness * (0.75 + 0.25 * math.random()) end
				if flash.battery <= 0 then flash.on = false; spot.Enabled = false; player:SetAttribute("FlashlightOn", false) end
			else
				flash.battery = math.min(flash.cap, flash.battery + dt / 3)
			end
			player:SetAttribute("FlashlightBattery", flash.battery / flash.cap)
		end
	end)
	-- dim shadowless fill on the character: the floor underfoot must always read
	local function onChar(char)
		local hrp = char:WaitForChild("HumanoidRootPart", 10)
		if not hrp then return end
		fill = Instance.new("PointLight")
		fill.Name = "LD_Fill"; fill.Range = f.fill_range or 9; fill.Brightness = f.fill_brightness or 0.25
		fill.Shadows = false; fill.Color = Color3.fromRGB(200, 210, 230); fill.Parent = hrp
	end
	if player.Character then task.spawn(onChar, player.Character) end
	player.CharacterAdded:Connect(onChar)
end

------------------------------------------------------------------------------------ calibration
function D.showCalibration()
	local gui = Instance.new("ScreenGui")
	gui.Name = "LD_Calibration"; gui.IgnoreGuiInset = true; gui.ResetOnSpawn = false; gui.DisplayOrder = 100
	local bg = Instance.new("Frame"); bg.Size = UDim2.fromScale(1, 1); bg.BackgroundColor3 = Color3.new(0, 0, 0); bg.Parent = gui
	local codes = {8, 18, 32}
	for i, c in ipairs(codes) do
		local sq = Instance.new("Frame")
		sq.Size = UDim2.fromOffset(120, 120); sq.Position = UDim2.new(0.5, (i - 2) * 160 - 60, 0.42, -60)
		sq.BackgroundColor3 = Color3.fromRGB(c, c, c); sq.BorderSizePixel = 0; sq.Parent = bg
	end
	local txt = Instance.new("TextLabel")
	txt.Size = UDim2.new(1, 0, 0, 60); txt.Position = UDim2.fromScale(0, 0.6); txt.BackgroundTransparency = 1
	txt.TextColor3 = Color3.fromRGB(200, 200, 200); txt.TextScaled = true; txt.Font = Enum.Font.GothamMedium
	txt.Text = "Adjust until the middle square is just visible and the left one is not"; txt.Parent = bg
	local function btn(label, x, fn)
		local b = Instance.new("TextButton")
		b.Size = UDim2.fromOffset(90, 50); b.Position = UDim2.new(0.5, x, 0.72, 0); b.Text = label
		b.TextScaled = true; b.BackgroundColor3 = Color3.fromRGB(40, 40, 40); b.TextColor3 = Color3.new(1, 1, 1)
		b.Parent = bg; b.MouseButton1Click:Connect(fn)
	end
	btn("-", -150, function() D.setBrightnessOffset(offset - 0.25) end)
	btn("+", 60, function() D.setBrightnessOffset(offset + 0.25) end)
	btn("Done", -45, function() gui:Destroy() end)
	gui.Parent = player:WaitForChild("PlayerGui")
	return gui
end

--------------------------------------------------------------------------------------------- start
function D.start(config)
	cfg = config
	offset = player:GetAttribute("LightingOffset") or 0
	D.setLook(cfg.default_look, 0)
	zoneLook = cfg.default_look
	if cfg.zones ~= false then task.spawn(zoneLoop) end
	for _, g in ipairs(cfg.flicker or {}) do startFlicker(g) end
	workspace:GetAttributeChangedSignal("LightingBlackout"):Connect(function()
		blackout(workspace:GetAttribute("LightingBlackout") == true)
	end)
	if workspace:GetAttribute("LightingBlackout") then blackout(true) end
	if cfg.flashlight then setupFlashlight(cfg.flashlight) end
	return D
end

return D
