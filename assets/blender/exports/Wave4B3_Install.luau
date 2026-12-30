--!strict
-- Wave4B3_Install.luau — Pasang otomatis 6 aset Blender Gelombang 4B-3 (Panggung, BangkuPenonton, Bianglala)
-- Prasyarat: 6 template Approved di ServerStorage.AssetTemplates.Environment (via open_cloud_invoke model/fbx + insert_asset).
-- Menempatkan seluruh aset tepat di atas 3 Pad 4B-3 (topY = 1.08), menghindarkan tabrakan StreetGoal (-44/-34, -188).

local ServerStorage = game:GetService("ServerStorage")
local envTpl = ServerStorage:FindFirstChild("AssetTemplates") and ServerStorage.AssetTemplates:FindFirstChild("Environment")
assert(envTpl, "Folder ServerStorage.AssetTemplates.Environment belum ada!")

local envRoot = workspace:FindFirstChild("Environment")
assert(envRoot, "Folder Workspace.Environment belum ada!")

local required = {
	"NMT_Env_Panggung",
	"NMT_Env_BangkuPenonton",
	"NMT_Env_Bianglala_Base",
	"NMT_Env_Bianglala_AFrame",
	"NMT_Env_Bianglala_Wheel",
	"NMT_Env_Bianglala_Gondola",
}
for _, name in ipairs(required) do
	assert(envTpl:FindFirstChild(name), "Template 4B-3 hilang: " .. name)
end

local SIGN_IDS = {
	PANGGUNG = "rbxassetid://95669291039293",
	BACKDROP = "rbxassetid://71053638460637",
	BIANGLALA = "rbxassetid://105891944766571",
}

local LED_COLORS = {
	_LED_Magenta = Color3.fromHex("#FF4AC2"),
	_LED_Cyan = Color3.fromHex("#3CE8FF"),
	_LED_Gold = Color3.fromHex("#FFD84A"),
	_LED_Biru = Color3.fromHex("#4C8CFF"),
	_LED_Hijau = Color3.fromHex("#4EFF8C"),
	_LED_Oranye = Color3.fromHex("#FF8B3A"),
}

local GONDOLA_COLORS = {
	Color3.fromHex("#D92B2B"), -- merah vivid
	Color3.fromHex("#F0A81E"), -- kuning emas vivid
	Color3.fromHex("#2979E8"), -- biru vivid
	Color3.fromHex("#2EA854"), -- hijau vivid
	Color3.fromHex("#8F3CE0"), -- ungu vivid
	Color3.fromHex("#F26829"), -- koral-oranye vivid
}

local PAD_TOP_Y = 1.08
local HUB_HEIGHT = 31.5
local GONDOLA_COUNT = 12
local GONDOLA_ATTACH_R = 21.6

-- Helper: hitung world AABB setelah reset rotasi ke identitas
local function getWorldBounds(model: Model): (Vector3, Vector3)
	local minX, minY, minZ = math.huge, math.huge, math.huge
	local maxX, maxY, maxZ = -math.huge, -math.huge, -math.huge
	for _, d in ipairs(model:GetDescendants()) do
		if d:IsA("BasePart") then
			local h = d.Size / 2
			for _, sx in ipairs({ -1, 1 }) do
				for _, sy in ipairs({ -1, 1 }) do
					for _, sz in ipairs({ -1, 1 }) do
						local w = d.CFrame:PointToWorldSpace(Vector3.new(h.X * sx, h.Y * sy, h.Z * sz))
						minX, minY, minZ = math.min(minX, w.X), math.min(minY, w.Y), math.min(minZ, w.Z)
						maxX, maxY, maxZ = math.max(maxX, w.X), math.max(maxY, w.Y), math.max(maxZ, w.Z)
					end
				end
			end
		end
	end
	return Vector3.new(minX, minY, minZ), Vector3.new(maxX, maxY, maxZ)
end

-- Bersihkan SurfaceAppearance rusak & pasang TextureID + optional SurfaceGui LightInfluence=0
local function applySignGraphic(part: BasePart, imageId: string, doubleSided: boolean, canvasW: number, canvasH: number)
	for _, c in ipairs(part:GetChildren()) do
		if c:IsA("SurfaceAppearance") or c:IsA("SurfaceGui") then
			c:Destroy()
		end
	end
	if part:IsA("MeshPart") then
		part.TextureID = imageId
	end
	part.Material = Enum.Material.SmoothPlastic
	part.Color = Color3.fromRGB(255, 255, 255)
	part.CanCollide = false
	part.CastShadow = false

	local faces = doubleSided and { Enum.NormalId.Front, Enum.NormalId.Back } or { Enum.NormalId.Front }
	for _, face in ipairs(faces) do
		local sg = Instance.new("SurfaceGui")
		sg.Name = "SignGui_" .. face.Name
		sg.Adornee = part
		sg.Face = face
		sg.SizingMode = Enum.SurfaceGuiSizingMode.FixedSize
		sg.CanvasSize = Vector2.new(canvasW, canvasH)
		sg.LightInfluence = 0
		sg.Brightness = 0.95
		sg.AlwaysOnTop = false
		sg.Parent = part

		local img = Instance.new("ImageLabel")
		img.Name = "Graphic"
		img.Size = UDim2.fromScale(1, 1)
		img.BackgroundTransparency = 1
		img.Image = imageId
		img.ScaleType = Enum.ScaleType.Stretch
		img.Parent = sg
	end
end

-- 1. Normalisasi template (ground bottom-center untuk statis; HubPivot / HangerPin untuk Wheel & Gondola!)
for _, name in ipairs(required) do
	local tpl = envTpl:FindFirstChild(name) :: Model
	-- Reset rotasi & posisi ke identitas (0,0,0) agar tidak mewarisi rotasi acak ~30 deg saat insert
	tpl:PivotTo(CFrame.new(0, 0, 0))
	if name == "NMT_Env_Bianglala_Wheel" or name == "NMT_Env_Bianglala_Gondola" then
		-- Pertahankan pivot tepat di poros putar Wheel / pin gantungan atas Gondola!
		if name == "NMT_Env_Bianglala_Wheel" then
			local minV, maxV = getWorldBounds(tpl)
			local c = (minV + maxV) * 0.5
			for _, d in ipairs(tpl:GetDescendants()) do
				if d:IsA("BasePart") then
					d.CFrame = CFrame.new(-c) * d.CFrame
				end
			end
		else
			-- Gondola: pin gantungan atas tepat di titik Pivot (0,0,0); sudah terpusat oleh PivotTo(identity)
			-- Pastikan Frame & Shell tidak berubah relatif terhadap pin atas.
		end
	else
		local minV, maxV = getWorldBounds(tpl)
		local center = (minV + maxV) * 0.5
		local bottomCenter = Vector3.new(center.X, minV.Y, center.Z)
		-- Khusus Panggung: pastikan pusat X deck = 0 (deck simetris, tangga di tengah -Z)
		-- dan Bianglala_Base: center X platform = 0, center Z = 0 berdasarkan main platform
		if name == "NMT_Env_Bianglala_Base" then
			local plat = tpl:FindFirstChild("NMT_Env_Bianglala_Base_Platform", true) :: BasePart?
			if plat then
				-- Offset 1.25 karena tangga depan memanjangkan minZ sebesar 2.65
				bottomCenter = Vector3.new(plat.Position.X, minV.Y, plat.Position.Z + 1.225)
			end
		elseif name == "NMT_Env_Panggung" then
			local deck = tpl:FindFirstChild("NMT_Env_Panggung_Deck", true) :: BasePart?
			if deck then
				-- Center model pada deck center (bukan tangga depan)
				bottomCenter = Vector3.new(deck.Position.X, minV.Y, deck.Position.Z + 1.6125)
			end
		end
		for _, d in ipairs(tpl:GetDescendants()) do
			if d:IsA("BasePart") then
				d.CFrame = CFrame.new(-bottomCenter) * d.CFrame
			end
		end
	end
	tpl.WorldPivot = CFrame.new(0, 0, 0)

	for _, d in ipairs(tpl:GetDescendants()) do
		if d:IsA("BasePart") then
			d.Anchored = true
			if d:IsA("MeshPart") then
				pcall(function() d.CollisionFidelity = Enum.CollisionFidelity.Box end)
			end
			if d.Name:match("_Bohlam$") then
				d.Material = Enum.Material.Neon
				d.Color = Color3.fromHex("#FFD98A")
				d.CanCollide = false
				d.CastShadow = false
			elseif d.Name:match("_Hub$") then
				d.Material = Enum.Material.Neon
				d.Color = Color3.fromHex("#FFD98A")
				d.CanCollide = false
				d.CastShadow = false
			elseif d.Name:match("_Bunting$") then
				d.CanCollide = false
				d.CastShadow = false
			elseif d.Name:match("_Papan$") then
				d.CanCollide = false
				d.CastShadow = false
			elseif d.Name:match("_Backdrop$") then
				d.CanCollide = false
				d.CastShadow = false
			else
				local matchedLed = false
				for suffix, col in pairs(LED_COLORS) do
					if d.Name:sub(-#suffix) == suffix then
						d.Material = Enum.Material.Neon
						d.Color = col
						if d:IsA("MeshPart") then d.TextureID = "" end
						d.CanCollide = false
						d.CastShadow = false
						matchedLed = true
						break
					end
				end
				if not matchedLed then
					if name == "NMT_Env_Bianglala_Wheel" or name == "NMT_Env_Bianglala_Gondola" then
						d.CanCollide = false
						d.CastShadow = false
					else
						d.CanCollide = true
						d.CastShadow = true
					end
				end
			end
		end
	end
end

-- Terapkan grafis 2D crisp pada 3 template papan/backdrop
do
	local panggungTpl = envTpl:FindFirstChild("NMT_Env_Panggung")
	if panggungTpl then
		local p = panggungTpl:FindFirstChild("NMT_Env_Panggung_Papan", true) :: BasePart?
		if p then applySignGraphic(p, SIGN_IDS.PANGGUNG, true, 1024, 256) end
		local b = panggungTpl:FindFirstChild("NMT_Env_Panggung_Backdrop", true) :: BasePart?
		if b then applySignGraphic(b, SIGN_IDS.BACKDROP, false, 1024, 384) end
	end
	local baseTpl = envTpl:FindFirstChild("NMT_Env_Bianglala_Base")
	if baseTpl then
		local p = baseTpl:FindFirstChild("NMT_Env_Bianglala_Base_Papan", true) :: BasePart?
		if p then applySignGraphic(p, SIGN_IDS.BIANGLALA, true, 1024, 256) end
	end
end

-- 2. Pasang live ke Workspace.Environment.Wave4B3
local installed = envRoot:FindFirstChild("Wave4B3")
if installed then installed:Destroy() end
installed = Instance.new("Folder")
installed.Name = "Wave4B3"
installed.Parent = envRoot

-- A. PANGGUNG di Pad_Panggung (0, 1.08, -214), menghadap +Z (yaw 180 deg)
local panggung = (envTpl:FindFirstChild("NMT_Env_Panggung") :: Model):Clone()
panggung.Name = "NMT_Env_Panggung_01"
local panggungCF = CFrame.new(0, PAD_TOP_Y, -214) * CFrame.Angles(0, math.rad(180), 0)
panggung:PivotTo(panggungCF)
-- Jaga pemain dapat naik ke atas dek panggung: buat MeshPart Truss/Deck Box collidable;
-- gunakan MeshPart Deck non-collide + Box collider presisi hanya untuk lantai & 4 anak tangga agar mulus!
for _, d in ipairs(panggung:GetDescendants()) do
	if d:IsA("BasePart") and d.Name:match("_Deck$") then
		d.CanCollide = false
	end
end
do
	local deckCol = Instance.new("Part")
	deckCol.Name = "Panggung_DeckCollider"
	deckCol.Size = Vector3.new(42.6, 3.2, 20.6)
	deckCol.CFrame = panggungCF * CFrame.new(0, 1.6, 0.5)
	deckCol.Transparency = 1
	deckCol.Anchored = true
	deckCol.CanCollide = true
	deckCol.Parent = panggung
	for i = 0, 3 do
		local sh = (4 - i) * 0.8
		local stepCol = Instance.new("Part")
		stepCol.Name = "Panggung_StepCollider_" .. tostring(i + 1)
		stepCol.Size = Vector3.new(8.0, sh, 1.1)
		stepCol.CFrame = panggungCF * CFrame.new(0, sh * 0.5, -9.5 - (i + 0.5) * 1.1)
		stepCol.Transparency = 1
		stepCol.Anchored = true
		stepCol.CanCollide = true
		stepCol.Parent = panggung
	end
end
-- 4 Beam sorot dekoratif (0 SpotLight mahal, 100% mobile-friendly!)
local beamFolder = Instance.new("Folder")
beamFolder.Name = "SpotBeams"
beamFolder.Parent = panggung
local beamDefs = {
	{ name = "Spot_Gold_L",    src = Vector3.new(-12, 20.2, -7.8), dst = Vector3.new(-11.0, 3.2, 1.5),  col = Color3.fromHex("#FFE08A") },
	{ name = "Spot_Magenta_L", src = Vector3.new(-5,  20.2, -7.8), dst = Vector3.new(-3.5,  3.2, 2.5),  col = Color3.fromHex("#FF5FC0") },
	{ name = "Spot_Cyan_R",    src = Vector3.new(5,   20.2, -7.8), dst = Vector3.new(3.5,   3.2, 2.5),  col = Color3.fromHex("#4AE6FF") },
	{ name = "Spot_Amber_R",   src = Vector3.new(12,  20.2, -7.8), dst = Vector3.new(11.0,  3.2, 1.5),  col = Color3.fromHex("#FFB454") },
}
local beamAnchorPart = Instance.new("Part")
beamAnchorPart.Name = "SpotBeamHost"
beamAnchorPart.Size = Vector3.new(0.2, 0.2, 0.2)
beamAnchorPart.Transparency = 1
beamAnchorPart.Anchored = true
beamAnchorPart.CanCollide = false
beamAnchorPart.CastShadow = false
beamAnchorPart.CFrame = panggungCF
beamAnchorPart.Parent = beamFolder

for _, bd in ipairs(beamDefs) do
	local a0 = Instance.new("Attachment")
	a0.Name = bd.name .. "_Src"
	a0.Position = bd.src
	a0.Parent = beamAnchorPart

	local a1 = Instance.new("Attachment")
	a1.Name = bd.name .. "_Dst"
	a1.Position = bd.dst
	a1:SetAttribute("BasePos", bd.dst)
	a1.Parent = beamAnchorPart

	local beam = Instance.new("Beam")
	beam.Name = bd.name
	beam.Attachment0 = a0
	beam.Attachment1 = a1
	beam.Width0 = 0.85
	beam.Width1 = 7.2
	beam.FaceCamera = true
	beam.LightEmission = 0.85
	beam.LightInfluence = 0
	beam.Color = ColorSequence.new(bd.col)
	beam.Transparency = NumberSequence.new({
		NumberSequenceKeypoint.new(0.0, 0.58),
		NumberSequenceKeypoint.new(0.65, 0.82),
		NumberSequenceKeypoint.new(1.0, 1.0),
	})
	beam.Segments = 1
	beam.Parent = beamFolder
end

-- PointLight #1 & #2 (Shadows = false, budget 2-4 lampu baru!)
do
	local plHost = Instance.new("Part")
	plHost.Name = "PL_Panggung_Wash_Anchor"
	plHost.Size = Vector3.new(0.5, 0.5, 0.5)
	plHost.Transparency = 1
	plHost.Anchored = true
	plHost.CanCollide = false
	plHost.CFrame = panggungCF * CFrame.new(0, 12.0, -1.0)
	plHost.Parent = panggung
	local pl = Instance.new("PointLight")
	pl.Name = "PL_Panggung_Wash"
	pl.Color = Color3.fromHex("#FFD185")
	pl.Brightness = 0.85
	pl.Range = 46
	pl.Shadows = false
	pl.Parent = plHost

	local plHost2 = Instance.new("Part")
	plHost2.Name = "PL_Panggung_Marquee_Anchor"
	plHost2.Size = Vector3.new(0.5, 0.5, 0.5)
	plHost2.Transparency = 1
	plHost2.Anchored = true
	plHost2.CanCollide = false
	plHost2.CFrame = panggungCF * CFrame.new(0, 21.5, -12.5)
	plHost2.Parent = panggung
	local pl2 = Instance.new("PointLight")
	pl2.Name = "PL_Panggung_Marquee"
	pl2.Color = Color3.fromHex("#FFD98A")
	pl2.Brightness = 0.50
	pl2.Range = 28
	pl2.Shadows = false
	pl2.Parent = plHost2
end
panggung.Parent = installed

-- B. BANGKU PENONTON di Pad_BangkuPenonton (0, 1.08, -172), 2 kolom x 5 baris = 10 unit, lorong tengah 8.6 stud!
local benchFolder = Instance.new("Folder")
benchFolder.Name = "NMT_Env_BangkuPenonton"
benchFolder.Parent = installed
local benchTpl = envTpl:FindFirstChild("NMT_Env_BangkuPenonton") :: Model
local rowZs = { -182.0, -177.0, -172.0, -167.0, -162.0 }
local colXs = { -10.0, 10.0 }
local bIdx = 0
for _, bz in ipairs(rowZs) do
	for _, bx in ipairs(colXs) do
		bIdx += 1
		local b = benchTpl:Clone()
		b.Name = string.format("NMT_Env_BangkuPenonton_%02d", bIdx)
		b:PivotTo(CFrame.new(bx, PAD_TOP_Y, bz)) -- local -Z menghadap panggung!
		b.Parent = benchFolder
	end
end

-- C. BIANGLALA di Pad_Bianglala (86, 1.08, -216), yaw 158 deg menghadap plaza & gerbang depan!
local bianglalaFolder = Instance.new("Folder")
bianglalaFolder.Name = "NMT_Env_Bianglala"
bianglalaFolder.Parent = installed

local baseCF = CFrame.new(86, PAD_TOP_Y, -216) * CFrame.Angles(0, math.rad(158), 0)
local hubCF = baseCF * CFrame.new(0, HUB_HEIGHT, 0)

local bBase = (envTpl:FindFirstChild("NMT_Env_Bianglala_Base") :: Model):Clone()
bBase.Name = "Bianglala_Base"
bBase:PivotTo(baseCF)
bBase.Parent = bianglalaFolder

-- PointLight #3: wash hangat papan BIANGLALA & tangga naik (Shadows = false)
do
	local plHost3 = Instance.new("Part")
	plHost3.Name = "PL_Bianglala_Sign_Anchor"
	plHost3.Size = Vector3.new(0.5, 0.5, 0.5)
	plHost3.Transparency = 1
	plHost3.Anchored = true
	plHost3.CanCollide = false
	plHost3.CFrame = baseCF * CFrame.new(0, 9.8, -17.5)
	plHost3.Parent = bianglalaFolder
	local pl3 = Instance.new("PointLight")
	pl3.Name = "PL_Bianglala_Sign"
	pl3.Color = Color3.fromHex("#FFD98A")
	pl3.Brightness = 0.65
	pl3.Range = 32
	pl3.Shadows = false
	pl3.Parent = plHost3
end

local bAFrame = (envTpl:FindFirstChild("NMT_Env_Bianglala_AFrame") :: Model):Clone()
bAFrame.Name = "Bianglala_AFrame"
bAFrame:PivotTo(baseCF)
bAFrame.Parent = bianglalaFolder

local bWheel = (envTpl:FindFirstChild("NMT_Env_Bianglala_Wheel") :: Model):Clone()
bWheel.Name = "Bianglala_Wheel"
bWheel:PivotTo(hubCF)
bWheel:SetAttribute("HubPosition", hubCF.Position)
bWheel.Parent = bianglalaFolder

local gondolaFolder = Instance.new("Folder")
gondolaFolder.Name = "Bianglala_Gondolas"
gondolaFolder:SetAttribute("AttachRadius", GONDOLA_ATTACH_R)
gondolaFolder.Parent = bianglalaFolder

local gTpl = envTpl:FindFirstChild("NMT_Env_Bianglala_Gondola") :: Model
for i = 1, GONDOLA_COUNT do
	local angleOffset = (i - 1) * (2 * math.pi / GONDOLA_COUNT)
	local g = gTpl:Clone()
	g.Name = string.format("Gondola_%02d", i)
	g:SetAttribute("AngleOffset", angleOffset)
	local col = GONDOLA_COLORS[((i - 1) % #GONDOLA_COLORS) + 1]
	local shell = g:FindFirstChild("NMT_Env_Bianglala_Gondola_Shell", true) :: BasePart?
	if shell then
		if shell:IsA("MeshPart") then shell.TextureID = "" end
		shell.Color = col
		shell.Material = Enum.Material.SmoothPlastic
	end
	local localPin = Vector3.new(GONDOLA_ATTACH_R * math.cos(angleOffset), GONDOLA_ATTACH_R * math.sin(angleOffset), 0)
	local worldPin = hubCF:PointToWorldSpace(localPin)
	g:PivotTo(CFrame.new(worldPin) * hubCF.Rotation)
	g.Parent = gondolaFolder
end

-- D. 4 Anchor Kembang Api di langit belakang (Z = -270..-288, Y = 74..92)
local fwFolder = Instance.new("Folder")
fwFolder.Name = "FireworkAnchors"
fwFolder.Parent = installed
local fwPositions = {
	Vector3.new(-32, 78, -274),
	Vector3.new(12,  90, -286),
	Vector3.new(54,  82, -278),
	Vector3.new(96,  86, -272),
}
local fwPalettes = {
	Color3.fromHex("#FFE4A6"), -- emas hangat
	Color3.fromHex("#FFF3DA"), -- putih krem
	Color3.fromHex("#FF8A5B"), -- koral-oranye
	Color3.fromHex("#6CE8FF"), -- aksen cyan-pink
}
for i, pos in ipairs(fwPositions) do
	local p = Instance.new("Part")
	p.Name = string.format("FW_Anchor_%02d", i)
	p.Size = Vector3.new(1, 1, 1)
	p.Position = pos
	p.Transparency = 1
	p.Anchored = true
	p.CanCollide = false
	p.CastShadow = false
	p.Parent = fwFolder

	local pe = Instance.new("ParticleEmitter")
	pe.Name = "Burst"
	pe.Enabled = false
	pe.Rate = 0
	pe.Texture = "rbxasset://textures/particles/sparkles_main.dds"
	pe.LightEmission = 1
	pe.LightInfluence = 0
	pe.Lifetime = NumberRange.new(1.3, 2.2)
	pe.Speed = NumberRange.new(26, 44)
	pe.SpreadAngle = Vector2.new(180, 180)
	pe.Drag = 2.6
	pe.Acceleration = Vector3.new(0, -14, 0)
	pe.Color = ColorSequence.new({
		ColorSequenceKeypoint.new(0.0, Color3.fromHex("#FFF8E6")),
		ColorSequenceKeypoint.new(0.45, fwPalettes[i]),
		ColorSequenceKeypoint.new(1.0, Color3.fromHex("#FF7AB8")),
	})
	pe.Size = NumberSequence.new({
		NumberSequenceKeypoint.new(0.0, 2.2),
		NumberSequenceKeypoint.new(0.3, 1.8),
		NumberSequenceKeypoint.new(1.0, 0.15),
	})
	pe.Transparency = NumberSequence.new({
		NumberSequenceKeypoint.new(0.0, 0.0),
		NumberSequenceKeypoint.new(0.65, 0.15),
		NumberSequenceKeypoint.new(1.0, 1.0),
	})
	pe.Parent = p
end

print("[Wave4B3_Install] SELESAI! Panggung=1, BangkuPenonton=10, Bianglala=(Base+AFrame+Wheel+12 Gondola), SpotBeams=4, FireworkAnchors=4, NewPointLights=3 (Shadows=false)")
