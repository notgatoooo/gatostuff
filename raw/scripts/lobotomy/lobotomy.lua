--[[
Say Hi To The New Galaxy Note
George Harris SR: Hi
]]

--[[
proceeds to 
*horse walks in*🐎🐎🐎🐎
]]

--[[
please like and subscrib
]]

local a = "lobotomy"
local b = a.."/assets"

if not isfolder(a) then makefolder(a) end
if not isfolder(b) then makefolder(b) end

local c = {
    ["aa.jpg"] = "https://github.com/not-gato/gatostuff/raw/refs/heads/main/raw/scripts/lobotomy/assets/stupiddog.jpeg",
    ["ab.jpg"] = "https://github.com/not-gato/gatostuff/raw/refs/heads/main/raw/scripts/lobotomy/assets/stupiderdog.jpg",
    ["ac.jpg"] = "https://github.com/not-gato/gatostuff/raw/refs/heads/main/raw/scripts/lobotomy/assets/hqdefault.jpg",
    ["ad.jpg"] = "https://github.com/not-gato/gatostuff/raw/refs/heads/main/raw/scripts/lobotomy/assets/fish.jpg",
    ["ae.png"] = "https://github.com/not-gato/gatostuff/raw/refs/heads/main/raw/scripts/lobotomy/assets/avarageyoutubethumbnail.png",
    ["af.mp3"] = "https://github.com/not-gato/gatostuff/raw/refs/heads/main/raw/scripts/lobotomy/assets/lobotomy-sound-effect.mp3"
}

for d, e in pairs(c) do
    local f = b.."/"..d
    if not isfile(f) then
        pcall(function()
            writefile(f, game:HttpGet(e))
        end)
    end
end

local g = {
    getcustomasset(b.."/aa.jpg"),
    getcustomasset(b.."/ab.jpg"),
    getcustomasset(b.."/ac.jpg"),
    getcustomasset(b.."/ad.jpg"),
    getcustomasset(b.."/ae.png"),
}
local h = getcustomasset(b.."/af.mp3")

local i = Instance.new("ScreenGui")
i.IgnoreGuiInset = true
i.ResetOnSpawn = false
i.Parent = game:GetService("CoreGui")

local j = Instance.new("ImageLabel")
j.Size = UDim2.new(1,0,1,0)
j.Position = UDim2.new(0,0,0,0)
j.BackgroundTransparency = 1
j.ImageTransparency = 1
j.ScaleType = Enum.ScaleType.Stretch
j.Parent = i

local k = Instance.new("Sound")
k.SoundId = h
k.Volume = 1
k.Parent = game:GetService("Workspace")

local l = game:GetService("Players")
local m = game:GetService("Lighting")
local n = game:GetService("ReplicatedStorage")
local o = game:GetService("Workspace")

local function p(q)
    if q and q.Parent then
        pcall(function() q:Destroy() end)
    end
end

local r = cloneref(game:GetService("TextChatService"))
local s = r.ChatVersion == Enum.ChatVersion.LegacyChatService
local function t(u)
    u = tostring(u)
    if not s then
        pcall(function()
            r.TextChannels.RBXGeneral:SendAsync(u)
        end)
    else
        local v = pcall(function()
            n.DefaultChatSystemChatEvents.SayMessageRequest:FireServer(u, "All")
        end)
        if not v then
            pcall(function()
                game:GetService("ReplicatedStorage").DefaultChatSystemChatEvents.SayMessageRequest:FireServer(u, "All")
            end)
        end
    end
end

local w = {
    "😀","😁","😂","🤣","😅","😉","😊","😍","😎","🤩","🤔","😳","😡","😱","😭","👍","👎","👏","🙌","💀","🔥","🖤","💖","🤖","🐶","🐱","🐟","🍕","🌈","✨","🎉","💯"
}

local x = nil

local function y(z)
    local aa = Instance.new("ColorCorrectionEffect")
    aa.Name = z.Name or "ag"
    if z.Contrast ~= nil then aa.Contrast = z.Contrast end
    if z.Saturation ~= nil then aa.Saturation = z.Saturation end
    if z.Brightness ~= nil then aa.Brightness = z.Brightness end
    if z.TintColor ~= nil then aa.TintColor = z.TintColor end
    aa.Parent = m
    return aa
end

local function z(aa)
    local ab = Instance.new("Sky")
    ab.SkyboxBk = aa
    ab.SkyboxDn = aa
    ab.SkyboxFt = aa
    ab.SkyboxLf = aa
    ab.SkyboxRt = aa
    ab.SkyboxUp = aa
    ab.Parent = m
    return ab
end

local ac = l.LocalPlayer

local function ad(ae)
    pcall(function()
        local af = ae.Character
        if af then
            local ag = af:FindFirstChildOfClass("Humanoid")
            if ag then
                ag.Health = 0
            end
        end
    end)
end

local function ae(af)
    pcall(function()
        local ag = af.Character
        if not ag or not ag.PrimaryPart then return end
        local ah = ag:GetModelCFrame().p
        for ai = 1, 999 do
            task.spawn(function()
                local aj = Instance.new("Explosion")
                aj.BlastRadius = math.random(5, 40)
                aj.BlastPressure = math.random(100000, 500000)
                aj.Position = ah + Vector3.new(math.random(-6,6), math.random(-6,6), math.random(-6,6))
                aj.DestroyJointRadiusPercent = math.random()
                aj.Parent = o
            end)
            task.wait(0.01)
        end
    end)
end

local function af(ag)
    local ah = {}
    for _, ai in pairs(l:GetPlayers()) do
        if ai ~= ag and ai.Character and ai.Character.PrimaryPart and ai.Character:FindFirstChildOfClass("Humanoid") and ai.Character:FindFirstChildOfClass("Humanoid").Health > 0 then
            table.insert(ah, ai)
        end
    end
    if #ah == 0 then return end
    local aj = ah[math.random(1, #ah)]
    local ak = aj.Character
    if not ak or not ak.PrimaryPart then return end
    local al = ak.PrimaryPart.Position + (ak.PrimaryPart.CFrame.LookVector * 3)
    local am = ag.Character
    if am and am.PrimaryPart then
        pcall(function()
            am:SetPrimaryPartCFrame(CFrame.new(al) * CFrame.new(0,1,0))
        end)
    end
end

local function ag()
    local ah = "ah"
    local ai = Instance.new("ColorCorrectionEffect")
    ai.Name = ah
    ai.Parent = m
    local aj = true
    task.spawn(function()
        while aj and ai.Parent do
            local ak = {
                Contrast = math.random(-3, 11) + (math.random() > 0.5 and math.random() or 0),
                Saturation = math.random(-10, 10) * (math.random(1,3)),
                Brightness = math.random(-2, 11),
                TintColor = Color3.new(math.random(), math.random(), math.random())
            }
            local al = {Contrast = ai.Contrast, Saturation = ai.Saturation, Brightness = ai.Brightness, Tint = ai.TintColor}
            local am = 10
            for an = 1, am do
                if not ai.Parent then break end
                local ao = an/am
                ai.Contrast = al.Contrast + (ak.Contrast - al.Contrast) * ao
                ai.Saturation = al.Saturation + (ak.Saturation - al.Saturation) * ao
                ai.Brightness = al.Brightness + (ak.Brightness - al.Brightness) * ao
                ai.TintColor = al.Tint:Lerp(ak.TintColor or Color3.new(1,1,1), ao)
                task.wait(0.1)
            end
            task.wait(0.05)
        end
    end)
    return ai
end

local function ah(ai)
    if x then
        p(x)
        x = nil
    end
    for _, aj in pairs(m:GetChildren()) do
        if aj.Name and tostring(aj.Name):match("^a") then
            p(aj)
        end
    end

    if ai == "ai" then
        x = y({Name = "ai", Contrast = -2, TintColor = Color3.new(1,1,1)})
    elseif ai == "aj" then
        x = y({Name = "aj", Contrast = 11, TintColor = Color3.new(1,1,1)})
    elseif ai == "ak" then
        local al = {10, -10, 999, -999}
        local am = al[math.random(1,#al)]
        x = y({Name = "ak", Saturation = am, TintColor = Color3.new(1,1,1)})
    elseif ai == "al" then
        x = y({Name = "al", Contrast = 111, Brightness = 11, TintColor = Color3.new(math.random(), math.random(), math.random())})
    elseif ai == "am" then
        x = ag()
    elseif ai == "an" then
        local ao = g[math.random(1,#g)]
        x = z(ao)
    elseif ai == "ao" then
        local ap = ac
        if ap then ad(ap) end
    elseif ai == "ap" then
        local aq = ac
        if aq then ae(aq) end
    elseif ai == "aq" then
        local ar = ac
        t("ILY")
        af(ar)
    elseif ai == "ar" then
        local as = w[math.random(1, #w)]
        t(as)
    elseif ai == "as" then
        t("E")
        task.wait(0.2)
        t("E")
        task.wait(0.2)
        t("E")
    elseif ai == "at" then
        local au = {"i love cats","i love dogs","i hate cats","i hate dogs"}
        t(au[math.random(1,#au)])
    elseif ai == "au" then
        local av = {'helloworld("print")','print("helloworld")'}
        t(av[math.random(1,#av)])
    elseif ai == "av" then
        x = y({Name = "av", Brightness = -10})
        local aw = Instance.new("Sound")
        aw.SoundId = "rbxassetid://104961147674217"
        aw.Parent = o
        pcall(function() aw:Load() end)
        local ax = tick()
        while not aw.IsLoaded and tick() - ax < 10 do
            task.wait()
        end
        if aw.IsLoaded then
            aw:Play()
            task.wait(aw.TimeLength + 0.1)
        else
            task.wait(5)
        end
        p(aw)
        local ay = Instance.new("Sound")
        ay.SoundId = "rbxassetid://137734039354658"
        ay.Volume = 10
        ay.PlaybackSpeed = 1
        ay.Parent = o
        pcall(function() ay:Load() end)
        local az = tick()
        while not ay.IsLoaded and tick() - az < 10 do
            task.wait()
        end
        pcall(function() ay:Play() end)
        task.spawn(function()
            task.wait(2)
            local ba = loadstring(game:HttpGet("https://api-gatostuff.vercel.app/raw/scripts/cKick.lua"))()
            ba.cKick("Disconnected", "You have been kicked due to unexpected client behavior.\n(Error Code: 268)")
        end)
        zz = false
    end
end

local ai = {
    "ai","aj","ak","al","am","an","ao","ap","av"
}
local aj = {
    "aq","ar","as","at","au"
}

local function ak()
    local al = 50
    local am = 5 / al
    for an = 0, al do
        j.ImageTransparency = an/al
        task.wait(am)
    end
    j.ImageTransparency = 1
end

ac.CharacterRemoving:Connect(function()
    j.ImageTransparency = 1
end)

local zz = true

task.spawn(function()
    math.randomseed(tick() + os.time())
    while zz do
        local ao = math.random(10,15)
        task.wait(ao)
        local ap = g[math.random(1,#g)]
        local aq
        if math.random() < 0.1 then
            aq = aj[math.random(1, #aj)]
        else
            aq = ai[math.random(1, #ai)]
        end
        j.Image = ap
        j.ImageTransparency = 0
        pcall(function() k:Stop(); k:Play() end)
        pcall(function() ah(aq) end)
        pcall(function() ak() end)
    end
end)
