--[[ roblox-lighting: audit a place's lighting (execute_luau, Edit or Client). Prints PROBLEMS first,
then a summary. Every check is a trap someone hit (references/engine.md, references/practice.md). ]]
local Lighting = game:GetService("Lighting")
local problems, info = {}, {}
local function P(s) table.insert(problems, s) end
local function I(s) table.insert(info, s) end

-- global state
local okS, style = pcall(function() return Lighting.LightingStyle.Name end)
local okP, prio = pcall(function() return Lighting.PrioritizeLightingQuality end)
I(string.format("LightingStyle %s, PrioritizeLightingQuality %s, GlobalShadows %s, Brightness %.2f, Exposure %.2f, ClockTime %.1f",
	okS and style or "?", okP and tostring(prio) or "?", tostring(Lighting.GlobalShadows), Lighting.Brightness,
	Lighting.ExposureCompensation, Lighting.ClockTime))
I(string.format("Ambient %s  OutdoorAmbient %s  EnvDiffuse %.2f  EnvSpecular %.2f", tostring(Lighting.Ambient),
	tostring(Lighting.OutdoorAmbient), Lighting.EnvironmentDiffuseScale, Lighting.EnvironmentSpecularScale))
local counts = {}
for _, c in ipairs(Lighting:GetChildren()) do counts[c.ClassName] = (counts[c.ClassName] or 0) + 1 end
local hasAtmo, hasSky = (counts.Atmosphere or 0) > 0, (counts.Sky or 0) > 0
if hasAtmo and (Lighting.FogEnd < 10000 or Lighting.FogStart > 0) then
	P("Fog values set while an Atmosphere exists: Fog is IGNORED (use one or the other)")
end
if hasAtmo and not hasSky then P("Atmosphere without a Sky: add a Sky (Atmosphere samples the sky's colours)") end
for _, cls in ipairs({"Atmosphere", "Sky"}) do
	if (counts[cls] or 0) > 1 then P(cls .. " x" .. counts[cls] .. " in Lighting: keep one") end
end
for _, cls in ipairs({"ColorCorrectionEffect", "BloomEffect"}) do
	if (counts[cls] or 0) > 1 then P(cls .. " x" .. counts[cls] .. ": these COMPOSE (tints multiply, blooms add) - intended?") end
end
if Lighting:FindFirstChildWhichIsA("Clouds") then P("Clouds under Lighting do not render: parent them to Terrain") end
local amb = Lighting.Ambient
if Lighting.Brightness == 0 and math.max(amb.R, amb.G, amb.B) < 0.02 then
	P("Brightness 0 with Ambient near black: anything not lit by a local light is invisible (and shadows vanish below quality 4)")
end

-- lights
local byClass, shadowed, enabled = {}, {}, 0
local cells = {}
local neon, neonInMains = 0, 0
local perParent = {}
for _, d in ipairs(workspace:GetDescendants()) do
	if d:IsA("Light") then
		byClass[d.ClassName] = (byClass[d.ClassName] or 0) + 1
		if d.Enabled then enabled += 1 end
		local host = d.Parent
		local part = host and (host:IsA("Attachment") and host.Parent or host)
		local pos = (host and host:IsA("Attachment")) and host.WorldPosition or (part and part:IsA("BasePart") and part.Position)
		if d.Range > 120 then P(d:GetFullName() .. " Range " .. d.Range .. " (engine clamps at 120)") end
		if d.Shadows then
			shadowed[d.ClassName] = (shadowed[d.ClassName] or 0) + 1
			if okS and style == "Soft" then P(d:GetFullName() .. " Shadows on under LightingStyle Soft: local-light shadows need Realistic") end
			if d:IsA("PointLight") and d.Range > 40 then P(d:GetFullName() .. " shadowed PointLight Range " .. d.Range .. ": the costliest light; use a narrow SpotLight") end
			if (d:IsA("SpotLight") or d:IsA("SurfaceLight")) and d.Angle > 120 then
				I(d:GetFullName() .. " shadowed " .. d.ClassName .. " Angle " .. d.Angle .. " (over 120 costs like a point light)")
			end
			if d:IsA("PointLight") and part then
				perParent[part] = (perParent[part] or 0) + 1
				if perParent[part] == 2 then P(part:GetFullName() .. " holds 2+ shadowed PointLights: shadows break; one per part") end
			end
			if pos then
				local key = math.floor(pos.X / 64) .. "," .. math.floor(pos.Z / 64)
				cells[key] = (cells[key] or 0) + 1
			end
		end
		if not part or not part:IsDescendantOf(workspace) then P(d:GetFullName() .. " is not under a part/attachment in Workspace") end
		if pos then
			local ov = OverlapParams.new(); ov.FilterType = Enum.RaycastFilterType.Exclude
			ov.FilterDescendantsInstances = { part }
			local inside = workspace:GetPartBoundsInRadius(pos, 0.05, ov)
			for _, o in ipairs(inside) do
				if o.Transparency < 0.9 and o.CanCollide then
					P(d:GetFullName() .. " sits INSIDE " .. o:GetFullName() .. " (light flickers or is swallowed: move it out)")
					break
				end
			end
		end
	elseif d:IsA("BasePart") and d.Material == Enum.Material.Neon then
		neon += 1
	end
end
local nlights = 0
for _, n in pairs(byClass) do nlights += n end
local parts = {}
for cls, n in pairs(byClass) do table.insert(parts, cls .. " " .. n .. " (" .. (shadowed[cls] or 0) .. " shadowed)") end
I("lights: " .. nlights .. " total, " .. enabled .. " enabled - " .. table.concat(parts, ", "))
local worst, wk = 0, nil
for k, n in pairs(cells) do if n > worst then worst, wk = n, k end end
if worst > 0 then I("densest 64-stud cell: " .. worst .. " shadowed lights at cell " .. wk) end
if worst > 8 then P("a 64-stud cell holds " .. worst .. " shadowed lights: per-frame shadow caps and weak devices will drop them") end
if neon > 0 and (counts.BloomEffect or 0) == 0 then
	I(neon .. " Neon parts and no BloomEffect: no halo (Neon glows through bloom; it lights nothing)")
end
local guis = 0
for _, g in ipairs(workspace:GetDescendants()) do
	if g:IsA("SurfaceGui") and g.LightInfluence > 0 then guis += 1 end
end
if guis > 0 and math.max(amb.R, amb.G, amb.B) < 0.12 then
	I(guis .. " SurfaceGuis with LightInfluence > 0 in a dark look: signs and screens go dark (set 0 for anything that should glow)")
end
local hl = 0
for _, h in ipairs(workspace:GetDescendants()) do if h:IsA("Highlight") then hl += 1 end end
if hl > 200 then P(hl .. " Highlights: only 255 render at once (disabled ones still count)") end

return (#problems > 0 and ("PROBLEMS (" .. #problems .. "):\n- " .. table.concat(problems, "\n- ") .. "\n") or "PROBLEMS: none\n")
	.. "SUMMARY:\n- " .. table.concat(info, "\n- ")
