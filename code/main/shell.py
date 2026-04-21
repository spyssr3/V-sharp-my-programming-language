#----------VARIABLE-ASSIGNMENT-------#
def MOV(parameters:tuple):
    variable=parameters[0]
    value=parameters[1] 
    if isinstance(value,str) and isinstance(variable,str) and value[0]=="<" and value[-1]==">": 
        variables[variable]=variables[value]
        return f"{variable}={value},value={variables[value]}"
    elif isinstance(variable,str) and variable[0]=="<" and variable[-1]==">":
        variables[variable]=value
        return (f"{variable}={value}")
    else:
        print (SyntaxError(f"invalid syntax"))
#----------VARIABLE-ASSIGNMENT-------#
def printER(value):
    for i in value:
        print (i)
    return
#-----------ADD-SUBTRACT-MULTIPLY----#        
def ADD(parameters):
    try:
        variable=parameters[0]
        value=parameters[1]
        variable_val=variables.get(variable,variable)
        value_val=variables.get(value,value)
        if not isinstance(variable_val,int) and isinstance(value_val,int):
            print (ArithmeticError(f"both have to be integers"))
        answer=variable_val+value_val
        if variable in variables:
            variables[variable]=answer
            return (f"{variable}={answer}")
        else:
            return (f"{answer}")
    except:
        return (f"{ArithmeticError("error")}")   
#-------------------------------------#
def SUB(parameters):
    try:
        variable=parameters[0]
        value=parameters[1]
        variable_val=variables.get(variable,variable)
        value_val=variables.get(value,value)
        if not isinstance(variable_val,int) and isinstance(value_val,int):
            print (ArithmeticError(f"both have to be integers"))
        answer=variable_val-value_val
        if variable in variables:
            variables[variable]=answer
            return (f"{variable}={answer}")
        else:
            return (f"{answer}")
    except:
        return (f"{ArithmeticError("ERROR NOT INTEGER")}")             
#---------------------------------------------#
def MUL(parameters):
    try:
        variable=parameters[0]
        value=parameters[1]
        variable_val=variables.get(variable,variable)
        value_val=variables.get(value,value)
        answer=variable_val*value_val
        if variable in variables:
            variables[variable]=answer
            return (f"{variable}={answer}")
        else:
            return (f"{answer}")
    except TypeError:
        return (ArithmeticError(f"atleast one has to be an integer since the other is a string"))
    except:
        return (f"{ArithmeticError("ERROR")}")   
#---------------------------------------------#    
def DIV(parameters):
    try:
        variable=parameters[0]
        value=parameters[1]
        variable_val=variables.get(variable,variable)
        value_val=variables.get(value,value)
        if not isinstance(variable_val,int) and isinstance(value_val,int):
            print (ArithmeticError(f"both have to be integers"))
        answer=variable_val/value_val
        if variable in variables:
            variables[variable]=answer
            return (f"{variable}={answer}")
        else:
            return (f"{answer}")
    except:
        return (f"{ArithmeticError('ERROR')}")   
#---------------------------------------------#
def MOD(parameters):
    try:
        variable=parameters[0]
        value=parameters[1]
        variable_val=variables.get(variable,variable)
        value_val=variables.get(value,value)
        if not isinstance(variable_val,int) and isinstance(value_val,int) and not variable in variables:
            return (ArithmeticError(f"both have to be integers"))
        answer=variable_val%value_val
        if variable in variables:
            variables[variable]=answer
            return (f"{variable}={answer}")
        else:
            return (f"{answer}")
    except:
        return (f"{ArithmeticError('ERROR')}")    
#-----------ADD-SUBTRACT-MULTIPLY----#

#------------GLOBALS-----------------#
syntax_commands={"MOV":MOV,"PRINT":printER,"ADD":ADD,"SUB":SUB,"MUL":MUL,"DIV":DIV,"MOD":MOD}
variables={}
#------------GLOBALS-----------------#

#----------EXCUTE-----------#
def excute(code_line):
    cmd=code_line[0]
    parameters=tuple(code_line[1:])
    #print (parameters)
    edited_paramters=Classer(parameters)
    if cmd.strip()!="" and cmd.strip() in syntax_commands:
        return syntax_commands[cmd.strip()](edited_paramters)
    else:
        return (code_line)
#----------EXCUTE-----------#

#------OBJECT--TYPE----------------#
def Classer(parameters:tuple):
    accesed_code_line=[]
    for things in parameters:
        if things.startswith("<") and things.endswith(">"):
            if things not in variables:
                variables[things]="UNDEFINED"
            accesed_code_line.append(things)
        elif things.lstrip("-").isdigit():
                accesed_code_line.append(int(things))
        else:
            accesed_code_line.append(str(things))
    return tuple(accesed_code_line)
#------OBJECT--TYPE----------------#

def shell():
    while True:
        print ("V#","version 1")
        ask=input(">>> ")
        token=ask.strip(" ").split(" ")
        if token[0]=="END":
            break
        else:  
            print (excute(token))
    return ("exiting shell")
    
