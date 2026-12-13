"""Verify ownership before a physical right-click, not just absence of a cast."""
from mock_runtime import lua

lua.execute(r'''
local E=EasyCast
E.db.world.enabled=true; E.db.world.selfModifier="none"; E.db.world.bypassModifier="none"
mouseFocus=WorldFrame; E:RefreshWorldHooks()
function UnitIsPlayer(u) return (UnitID(u)=="ally" or UnitID(u)=="me") and 1 or nil end
function UnitPlayerControlled(u) return (UnitID(u)=="otherpet" or UnitIsPlayer(u)) and 1 or 0 end
local friend=UnitIsFriend
function UnitIsFriend(a,b) return UnitID(b)~="neutral" and friend(a,b) end
local function hover(id)
    units.mouseover=id
    E:WorldMouseoverChanged()
    return GetBindingAction("BUTTON2")
end
local function hint(world,preview)
    for _,v in ipairs(E:TipEntries("friendly","mouseover",world,preview)) do
        if v.button=="RightButton" then return true end
    end
end
assert(E:SetBinding("friendly","RightButton","Heal"))
assert(E:SetBinding("friendly","LeftButton","Heal"))
assert(E:SetBinding("hostile","RightButton","Smite"))
local original="TURNORACTION"
local function bound(id) return string.find(hover(id),"^EASYCASTPRIMARY") end
assert(bound("enemy"))
-- No client extension: immediately release on mouseover, before any OnUpdate.
assert(hover("vendor")==original and not E.contextBindings.BUTTON2)
assert(not hint(true) and hint(false) and hint(true,true))
assert(E.contextBindings.BUTTON1 and E.contextBindings.BUTTON1.kind=="friendly")
E:WorldInput("down","RightButton","WorldFrame")
assert(hover(nil)==original and hover("enemy")==original)
E:WorldInput("up","RightButton","WorldFrame")
assert(not E.primaryPresses.RightButton and not E.nativeRun and table.getn(calls)==0)
assert(bound("ally") and hint(true))
local i=E.contextBindings.BUTTON2.index-216
E:WorldInput("down","RightButton","WorldFrame"); EasyCast_PrimaryBinding(i,"down")
fakeTime=fakeTime+.05
E:WorldInput("up","RightButton","WorldFrame"); EasyCast_PrimaryBinding(i,"up")
E:UpdateWorldPresses()
assert(table.getn(calls)==1 and calls[1].unit=="ally" and currentTarget=="enemy")
assert(bound("pet") and bound("otherpet") and bound("enemy"))
assert(hover("neutral")==original)
-- A cached NPC must not re-arm right-click when the pointer disappears.
currentTarget="vendor"; E:WorldTargetChanged()
assert(hover("vendor")==original and hover(nil)==original)
assert(not E:ResolveWorldTarget("RightButton",true))
currentTarget="enemy"; E:WorldTargetChanged()
local flags={vendor=4,quest=2,guard=0}
function GetUnitField(u,field)
    assert(field=="npcFlags")
    if UnitID(u)=="broken" then error("unsupported unit") end
    return flags[UnitID(u)]
end
assert(bound("guard") and hover("quest")==original and hover("vendor")==original)
assert(hover("broken")==original and hover("unknown")==original)
E.db.world.selfModifier="SHIFT-"
assert(E:ResolveWorldTarget("RightButton",true,"SHIFT-")=="player")
E:SetBinding("friendly","RightButton","")
assert(bound("ally") and E.contextBindings.BUTTON2.kind=="hostile")
assert(hover("vendor")==original and currentTarget=="enemy")
-- Restore the user's own binding, never hard-code TURNORACTION.
SetBinding("BUTTON2","CUSTOM")
assert(bound("enemy") and hover("quest")=="CUSTOM")
''')
print("NPC world interactions passed")
