"""Only a client block attributed to EasyCast should pause world casting."""
from mock_runtime import lua

lua.execute("""
local E=EasyCast
local onEvent=EasyCastEvents:GetScript("OnEvent")
onEvent(EasyCastEvents,"ADDON_ACTION_BLOCKED","EasyCastExtra","OtherAction")
assert(not E.worldBlocked and not E.lastBlock)
onEvent(EasyCastEvents,"ADDON_ACTION_BLOCKED","easycast","CastSpellByName")
assert(E.worldBlocked=="CastSpellByName" and E.lastBlock.name=="CastSpellByName")
onEvent(EasyCastEvents,"ADDON_ACTION_FORBIDDEN","EasyCast","TargetUnit")
assert(E.worldBlocked=="TargetUnit")
""")
print("PASS: client blocks match the full addon name regardless of case")
