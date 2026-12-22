#Local scope - declared and used within block
def testLocalVariable():
    local_variable = 10
    print("Local Variable: ", local_variable)

testLocalVariable()
# print("Local Variable: ", local_variable)

#Global Scope
global_variable = 100
def testGlobalVariable():
    print("Global Variable: ", global_variable)

testGlobalVariable()
print("Global Variable Outside Block: ", global_variable)