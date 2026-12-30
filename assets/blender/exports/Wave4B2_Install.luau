--!strict
-- Wave4B2_Install.luau — Pasang otomatis 8 aset Blender Gelombang 4B-2 (Master Plaza Festival)
-- Prasyarat: Import manual 8 .fbx dari assets/blender/exports/ ke ServerStorage.AssetTemplates.Environment
--   Setelan Import 3D: Scale Unit = Stud, Scale Factor = 1, Merge Meshes = false, Anchored = true.
-- Menempatkan seluruh 95 anchor dari Workspace.Environment.Pending4B2Anchors secara presisi
-- dan menghapus SignagePreview4B2 sementara setelah 3D asli terpasang.

local ServerStorage = game:GetService("ServerStorage")
local envTpl = ServerStorage:FindFirstChild("AssetTemplates") and ServerStorage.AssetTemplates:FindFirstChild("Environment")
assert(envTpl, "Folder ServerStorage.AssetTemplates.Environment belum ada!")

local envRoot = workspace:FindFirstChild("Environment")
local pending = envRoot and envRoot:FindFirstChild("Pending4B2Anchors")
assert(pending, "Folder Workspace.Environment.Pending4B2Anchors tidak ditemukan!")

local installed = envRoot:FindFirstChild("Wave4B2")
if installed then installed:Destroy() end
installed = Instance.new("Folder")
installed.Name = "Wave4B2"
installed.Parent = envRoot

local required = {
	"NMT_Env_GerbangFestival",
	"NMT_Env_PosTiket",
	"NMT_Env_PapanMenu",
	"NMT_Env_PagarKeliling",
	"NMT_Env_PohonTengahBesar",
	"NMT_Env_BangkuMelingkar",
	"NMT_Env_MejaMakan",
	"NMT_Env_TiangLampuTaman",
}
for _, name in ipairs(required) do
	assert(envTpl:FindFirstChild(name), "Template hilang: " .. name)
end

-- Normalisasi template ke origin bottom-center, Anchored=true, CollisionFidelity=Box
for _, name in ipairs(required) do
	local tpl = envTpl:FindFirstChild(name) :: Model
	local cf, sz = tpl:GetBoundingBox()
	tpl:PivotTo(CFrame.new(tpl:GetPivot().Position - Vector3.new(cf.Position.X, cf.Position.Y - sz.Y * 0.5, cf.Position.Z)))
	for _, d in ipairs(tpl:GetDescendants()) do
		if d:IsA("BasePart") then
			d.Anchored = true
			if d:IsA("MeshPart") then
				pcall(function() d.CollisionFidelity = Enum.CollisionFidelity.Box end)
			end
			if d.Name:find("_Daun") or d.Name:find("_Bohlam") or d.Name:find("_Lentera") then
				d.CanCollide = false
				d.CastShadow = false
				if d.Name:find("_Bohlam") or d.Name:find("_Lentera") then
					d.Material = Enum.Material.Neon
					d.Color = Color3.fromHex("#FFD98A")
				end
			elseif d.Name:find("_Papan") then
				d.CanCollide = false
			else
				d.CanCollide = true
			end
		end
	end
end

local counts: { [string]: number } = {}
for _, marker in ipairs(pending:GetChildren()) do
	if marker:IsA("BasePart") then
		local assetName = marker:GetAttribute("AssetName")
		if typeof(assetName) == "string" then
			local tpl = envTpl:FindFirstChild(assetName)
			if tpl then
				local clone = tpl:Clone()
				counts[assetName] = (counts[assetName] or 0) + 1
				clone.Name = string.format("%s_%02d", assetName, counts[assetName])
				local pos = marker.Position
				local yaw = marker:GetAttribute("YawDeg") or 0
				-- Khusus loket kedua di kiri dalam gerbang dibuat skala 0.85 sesuai konsep
				if assetName == "NMT_Env_PosTiket" and counts[assetName] == 2 then
					clone:ScaleTo(0.85)
				end
				-- Khusus GerbangFestival jangan halangi jalan: MeshPart arch non-collide, pasang Box collider pilar saja!
				if assetName == "NMT_Env_GerbangFestival" then
					for _, d in ipairs(clone:GetDescendants()) do
						if d:IsA("BasePart") then d.CanCollide = false end
					end
					for _, sx in ipairs({-11.6, 11.6}) do
						local col = Instance.new("Part")
						col.Name = "PillarCollider"
						col.Size = Vector3.new(4.2, 13.0, 4.2)
						col.Position = pos + Vector3.new(sx, 6.5, 0)
						col.Transparency = 1
						col.Anchored = true
						col.CanCollide = true
						col.Parent = clone
					end
				end
				clone:PivotTo(CFrame.new(pos) * CFrame.Angles(0, math.rad(yaw), 0))
				local group = installed:FindFirstChild(assetName) or Instance.new("Folder")
				group.Name = assetName
				group.Parent = installed
				clone.Parent = group
			end
		end
	end
end

-- Hapus SignagePreview4B2 sementara karena papan 3D bertekstur 2D asli sudah terpasang
local signPrev = envRoot:FindFirstChild("SignagePreview4B2")
if signPrev then signPrev:Destroy() end

print("[Wave4B2_Install] SELESAI! Ringkasan instance:")
for _, name in ipairs(required) do
	print(string.format("  %s = %d", name, counts[name] or 0))
end
