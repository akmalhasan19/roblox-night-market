--!strict
-- Wave4B1_Install.luau — Pemasang kanonik Gelombang 4B-1 ke Workspace/Environment/Wave4B1
-- Dijalankan di Roblox Studio Edit mode SETELAH 4 aset diunggah & disimpan di:
--   ServerStorage/AssetTemplates/Environment/
--     - NMT_Env_GerbangPasar     (_Struktur, _Lampion, _Papan)
--     - NMT_Env_TiangLampuTali   (_Pole, _Kabel, _Bohlam)
--     - NMT_Env_RukoFasad_01     (single MeshPart)
--     - NMT_Env_PohonPasar_01    (_Pot, _Daun)
--
-- Aman dijalankan ulang (idempoten). Tidak mengubah 12 plot aktif, JalanUtama,
-- StreetGoal, mekanik masak, maupun atlas lama 125391751330213.

local ServerStorage = game:GetService("ServerStorage")
local Workspace = game:GetService("Workspace")
local ReplicatedStorage = game:GetService("ReplicatedStorage")
local ChangeHistoryService = game:GetService("ChangeHistoryService")

local Palette = require(ReplicatedStorage:WaitForChild("Shared"):WaitForChild("Palette"))
local BULB_COLOR = Palette.Colors.BulbLight -- #FFD98A

local templatesRoot = ServerStorage:FindFirstChild("AssetTemplates")
local envTemplates = templatesRoot and templatesRoot:FindFirstChild("Environment")
if not envTemplates then
	error("[Wave4B1_Install] ServerStorage.AssetTemplates.Environment belum ditemukan. Unggah & simpan 4 template dulu.")
end

local function requireTemplate(name: string): Model
	local t = envTemplates:FindFirstChild(name)
	if not t or not t:IsA("Model") then
		error("[Wave4B1_Install] Template hilang atau bukan Model: " .. name)
	end
	return t :: Model
end

local tplGerbang = requireTemplate("NMT_Env_GerbangPasar")
local tplTiang = requireTemplate("NMT_Env_TiangLampuTali")
local tplRuko = requireTemplate("NMT_Env_RukoFasad_01")
local tplPohon = requireTemplate("NMT_Env_PohonPasar_01")

-- Pastikan folder tujuan bersih & idempoten
local envFolder = Workspace:FindFirstChild("Environment")
if not envFolder then
	envFolder = Instance.new("Folder")
	envFolder.Name = "Environment"
	envFolder.Parent = Workspace
end
local oldWave = envFolder:FindFirstChild("Wave4B1")
if oldWave then
	oldWave:Destroy()
end
local waveFolder = Instance.new("Folder")
waveFolder.Name = "Wave4B1"
waveFolder.Parent = envFolder

local function addSubFolder(name: string): Folder
	local f = Instance.new("Folder")
	f.Name = name
	f.Parent = waveFolder
	return f
end

local fGerbang = addSubFolder("GerbangPasar")
local fLampu = addSubFolder("TiangLampuTali")
local fRuko = addSubFolder("RukoFasad")
local fPohon = addSubFolder("PohonPasar")

local function attachPointLight(parent: BasePart, name: string, localOffset: Vector3, brightness: number, range: number)
	local att = Instance.new("Attachment")
	att.Name = name .. "_Anchor"
	att.Position = localOffset
	att.Parent = parent
	local pl = Instance.new("PointLight")
	pl.Name = name
	pl.Color = BULB_COLOR
	pl.Brightness = brightness
	pl.Range = range
	pl.Shadows = false -- Wajib mobile (Galaxy A16 >=30 FPS)
	pl.Enabled = true
	pl.Parent = att
	return pl
end

local function addBoxCollider(parent: Instance, name: string, worldPos: Vector3, size: Vector3)
	local p = Instance.new("Part")
	p.Name = name
	p.Size = size
	p.CFrame = CFrame.new(worldPos)
	p.Anchored = true
	p.CanCollide = true
	p.CanTouch = false
	p.CanQuery = false
	p.CastShadow = false
	p.Transparency = 1
	p.Material = Enum.Material.SmoothPlastic
	p.Parent = parent
	return p
end

local function cloneAt(tpl: Model, name: string, targetCF: CFrame, parent: Instance): Model
	local m = tpl:Clone()
	m.Name = name
	m:PivotTo(targetCF)
	m.Parent = parent
	return m
end

local lightCount = 0

-- 1. NMT_Env_GerbangPasar (1 landmark di Z=0.00, pilar +-11.0 di KakiLima topY=1.00)
do
	local m = cloneAt(tplGerbang, "NMT_Env_GerbangPasar_01", CFrame.new(0, 1.0, 0), fGerbang)
	local anchorPart: BasePart? = nil
	for _, d in ipairs(m:GetDescendants()) do
		if d:IsA("MeshPart") then
			d.Anchored = true
			if string.find(d.Name, "_Lampion", 1, true) then
				d.Material = Enum.Material.Neon
				d.CanCollide = false
				d.CastShadow = false
			elseif string.find(d.Name, "_Papan", 1, true) then
				d.Material = Enum.Material.SmoothPlastic
				d.CanCollide = false
				d.CastShadow = false
			else
				d.Material = Enum.Material.SmoothPlastic
				d.CanCollide = false
				d.CanQuery = false
				d.CastShadow = true
				anchorPart = d
			end
		end
	end
	addBoxCollider(m, "PillarCol_L", Vector3.new(-11.0, 10.5, 0.0), Vector3.new(3.2, 19.0, 3.2))
	addBoxCollider(m, "PillarCol_R", Vector3.new( 11.0, 10.5, 0.0), Vector3.new(3.2, 19.0, 3.2))
	if anchorPart then
		-- 1 lampu hangat utama di tengah lengkung gerbang (Shadows=false)
		local localOff = anchorPart.CFrame:PointToObjectSpace(Vector3.new(0, 15.6, 0))
		attachPointLight(anchorPart, "NMT_Gerbang_WarmLight", localOff, 1.15, 32)
		lightCount += 1
	end
	-- Pindahkan placeholder greybox ke backup ServerStorage (reversible, tidak dihapus permanen)
	local greybox = Workspace:FindFirstChild("Greybox")
	local oldGerbang = greybox and greybox:FindFirstChild("Gerbang")
	if oldGerbang then
		local backup = ServerStorage:FindFirstChild("GreyboxBackup_Gerbang")
		if backup then
			backup:Destroy()
		end
		oldGerbang.Name = "GreyboxBackup_Gerbang"
		oldGerbang.Parent = ServerStorage
	end
end

-- 2. NMT_Env_TiangLampuTali (7 bentangan ritmis di atas JalanUtama, base Y=1.00 KakiLima)
local lampZs = { -15, -47, -73, -99, -137, -163, -191 }
for idx, z in ipairs(lampZs) do
	local m = cloneAt(tplTiang, string.format("NMT_Env_TiangLampuTali_%02d", idx), CFrame.new(0, 1.0, z), fLampu)
	local polePart: BasePart? = nil
	for _, d in ipairs(m:GetDescendants()) do
		if d:IsA("MeshPart") then
			d.Anchored = true
			if string.find(d.Name, "_Bohlam", 1, true) then
				d.Material = Enum.Material.Neon
				d.CanCollide = false
				d.CastShadow = false
			elseif string.find(d.Name, "_Kabel", 1, true) then
				d.Material = Enum.Material.SmoothPlastic
				d.CanCollide = false
				d.CastShadow = false
			else
				d.Material = Enum.Material.SmoothPlastic
				d.CanCollide = false
				d.CanQuery = false
				d.CastShadow = true
				polePart = d
			end
		end
	end
	addBoxCollider(m, "PoleCol_L", Vector3.new(-8.55, 7.5, z), Vector3.new(0.95, 13.5, 0.95))
	addBoxCollider(m, "PoleCol_R", Vector3.new( 8.55, 7.5, z), Vector3.new(0.95, 13.5, 0.95))
	if polePart then
		-- 1 PointLight per bentangan di titik tengah kabel (BUKAN 1 per bohlam!)
		local localOff = polePart.CFrame:PointToObjectSpace(Vector3.new(0, 11.4, z))
		attachPointLight(polePart, string.format("NMT_LampuTali_Light_%02d", idx), localOff, 0.95, 32)
		lightCount += 1
	end
end

-- 3. NMT_Env_RukoFasad_01 (25 modul penutup cakrawala malam, 0 dynamic lights, CanCollide=false)
--    Rotasi: depan lokal Blender -Y -> Roblox -Z
--    Barat (X=-44): yaw -90 deg -> menghadap +X (timur/ke arah pasar)
--    Timur (X=+44): yaw +90 deg -> menghadap -X (barat/ke arah pasar); skip GangSamping Z=[-134..-76]
--    Utara (Z=-208): yaw 180 deg -> menghadap +Z (selatan/ke arah gerbang)
local rukoPlacements = {}
for _, z in ipairs({ -10, -26, -42, -58, -74, -90, -106, -122, -138, -154, -170, -186 }) do
	table.insert(rukoPlacements, { pos = Vector3.new(-44, 0, z), yawDeg = -90 })
end
for _, z in ipairs({ -10, -26, -42, -58, -142, -158, -174, -190 }) do
	table.insert(rukoPlacements, { pos = Vector3.new(44, 0, z), yawDeg = 90 })
end
for _, x in ipairs({ -32, -16, 0, 16, 32 }) do
	table.insert(rukoPlacements, { pos = Vector3.new(x, 0, -208), yawDeg = 180 })
end
for idx, r in ipairs(rukoPlacements) do
	local cf = CFrame.new(r.pos) * CFrame.Angles(0, math.rad(r.yawDeg), 0)
	local m = cloneAt(tplRuko, string.format("NMT_Env_RukoFasad_01_%02d", idx), cf, fRuko)
	for _, d in ipairs(m:GetDescendants()) do
		if d:IsA("MeshPart") then
			d.Anchored = true
			d.Material = Enum.Material.SmoothPlastic
			d.CanCollide = false
			d.CastShadow = false
		end
	end
end

-- 4. NMT_Env_PohonPasar_01 (12 pohon grounding organik; _Pot Box solid, _Daun non-collide & no shadow)
local treePlacements = {
	{ pos = Vector3.new(-17.5, 0, 4.5), yawDeg = 15 },
	{ pos = Vector3.new(17.5, 0, 4.5), yawDeg = 195 },
	{ pos = Vector3.new(-17.0, 0, -14.0), yawDeg = 80 },
	{ pos = Vector3.new(17.0, 0, -14.0), yawDeg = -60 },
	{ pos = Vector3.new(-24.0, 0, -105.0), yawDeg = 35 },
	{ pos = Vector3.new(-34.0, 0, -47.0), yawDeg = 140 },
	{ pos = Vector3.new(-34.0, 0, -105.0), yawDeg = 225 },
	{ pos = Vector3.new(-34.0, 0, -163.0), yawDeg = 60 },
	{ pos = Vector3.new(34.0, 0, -47.0), yawDeg = -110 },
	{ pos = Vector3.new(34.0, 0, -163.0), yawDeg = 15 },
	{ pos = Vector3.new(-17.5, 0, -197.5), yawDeg = 120 },
	{ pos = Vector3.new(17.5, 0, -197.5), yawDeg = -45 },
}
for idx, t in ipairs(treePlacements) do
	local cf = CFrame.new(t.pos) * CFrame.Angles(0, math.rad(t.yawDeg), 0)
	local m = cloneAt(tplPohon, string.format("NMT_Env_PohonPasar_01_%02d", idx), cf, fPohon)
	for _, d in ipairs(m:GetDescendants()) do
		if d:IsA("MeshPart") then
			d.Anchored = true
			d.Material = Enum.Material.SmoothPlastic
			if string.find(d.Name, "_Daun", 1, true) then
				d.CanCollide = false
				d.CastShadow = false
			else
				d.CanCollide = false
				d.CanQuery = false
				d.CastShadow = true
			end
		end
	end
	addBoxCollider(m, "PlanterCol", t.pos + Vector3.new(0, 0.675, 0), Vector3.new(3.8, 1.35, 3.8))
	addBoxCollider(m, "TrunkCol",   t.pos + Vector3.new(0, 3.9, 0),   Vector3.new(1.1, 5.2, 1.1))
end

ChangeHistoryService:SetWaypoint("Wave 4B-1 Environment Installed")
print(string.format("[Wave4B1_Install] Selesai: Gerbang=1, TiangLampuTali=%d, Ruko=%d, Pohon=%d, PointLightBaru=%d",
	#lampZs, #rukoPlacements, #treePlacements, lightCount))
