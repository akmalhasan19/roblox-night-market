--[[ roblox-lighting: restore the most recent backup made by apply_lighting.lua (execute_luau, Edit).
Set WHICH to a backup name to restore an older one; REMOVE_LIGHTS = true also deletes the LD_ lights
and attachments the applier placed (and puts back any part material it switched to Neon). ]]
local WHICH = nil
local REMOVE_LIGHTS = false

local Lighting = game:GetService("Lighting")
local root = game:GetService("ServerStorage"):FindFirstChild("LightingBackups")
if not root or #root:GetChildren() == 0 then return "no backups in ServerStorage.LightingBackups" end
local bk
if WHICH then bk = root:FindFirstChild(WHICH) else
	local kids = root:GetChildren()
	table.sort(kids, function(a, b) return a.Name < b.Name end)
	bk = kids[#kids]
end
if not bk then return "backup not found: " .. tostring(WHICH) end
for name, v in pairs(bk:GetAttributes()) do
	if name == "LightingStyle" then
		pcall(function() Lighting.LightingStyle = Enum.LightingStyle[v] end)
	else
		pcall(function() Lighting[name] = v end)
	end
end
for _, c in ipairs(Lighting:GetChildren()) do c:Destroy() end
for _, c in ipairs(bk:GetChildren()) do c:Clone().Parent = Lighting end
local removed = 0
if REMOVE_LIGHTS then
	for _, d in ipairs(workspace:GetDescendants()) do
		if d:IsA("Attachment") and d.Name == "LD_Att" then d:Destroy(); removed += 1 end
		if d:IsA("BasePart") and d:GetAttribute("LD_Material") then
			pcall(function() d.Material = Enum.Material[d:GetAttribute("LD_Material")] end)
			d:SetAttribute("LD_Material", nil)
		end
	end
end
return "restored " .. bk.Name .. (REMOVE_LIGHTS and (", removed " .. removed .. " LD lights") or "")
