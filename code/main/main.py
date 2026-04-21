from operator import lt,le,gt,ge,eq,ne
from shell import shell
#----------VARIABLE-ASSIGNMENT-------#
def MOV(parameters:tuple):
    variable=parameters[0]
    value=parameters[1] 
    if isinstance(value,str) and isinstance(variable,str) and value[0]=="<" and value[-1]==">": 
        variables[variable]=variables[value]
        return (f"{variable.strip(">").strip("<")}={value.strip(">").strip("<")},value={variables[value]}")
    elif isinstance(variable,str) and variable[0]=="<" and variable[-1]==">":
        variables[variable]=value
        return (f"{variable.strip(">").strip("<")}={value}")
    else:
        raise SyntaxError(f"invalid syntax {program_index+1}") 
#----------VARIABLE-ASSIGNMENT-------#

#------------OUTPUT----------------#
def printER(parameters:tuple):
    value=parameters[0]
    val=variables.get(value,value)
    #print (variables.get(value,value))
    output.append(val)
    return val
#------------OUTPUT----------------#
def get_val(parameters):
    variable=parameters[0]
    value=parameters[1]
    variable_val=variables.get(variable,variable)
    value_val=variables.get(value,value)
    if not isinstance(variable_val,int) or not isinstance(value_val,int):
        raise ArithmeticError(f"invalid syntax {program_index+1}")
    return variable_val,value_val

#-----------ADD-SUBTRACT-MULTIPLY----#        
def ADD(parameters):
    try:
        variable=parameters[0]
        variable_val,value_val=get_val(parameters)
        if variable in variables:
            answer=variable_val+value_val
            variables[variable]=answer
            return (f"{variable}={answer}")
        else:
            output.append(answer)
            return (f"{variable_val}+{value_val}={answer}")
    except:
        raise ArithmeticError(f"invalid syntax {program_index+1}")         
#---------------------------------------------#
def SUB(parameters):
    try:
        variable=parameters[0]
        variable_val,value_val=get_val(parameters)
        if variable in variables:
            answer=variable_val-value_val
            variables[variable]=answer
            return (f"{variable}={answer}")
        else:
            output.append(answer)
            return (f"{variable_val}-{value_val}={answer}")
    except:
        raise ArithmeticError(f"invalid syntax {program_index+1}")             
#---------------------------------------------#
def MUL(parameters):
    try:
        variable=parameters[0]
        variable_val,value_val=get_val(parameters)
        if variable in variables:
            answer=variable_val*value_val
            variables[variable]=answer
            return (f"{variable}={answer}")
        else:
            output.append(answer)
            return (f"{variable_val}*{value_val}={answer}")
    except:
        raise ArithmeticError(f"invalid syntax {program_index+1}") 
#---------------------------------------------#    
def DIV(parameters):
    try:
        variable=parameters[0]
        variable_val,value_val=get_val(parameters)
        if variable in variables:
            answer=variable_val/value_val
            variables[variable]=answer
            return (f"{variable}={answer}")
        else:
            output.append(answer)
            return (f"{variable_val}/{value_val}={answer}")
    except ZeroDivisionError:
        raise ZeroDivisionError(f"you are diving by zero")
    except:
        raise ArithmeticError(f"invalid syntax {program_index+1}")
    
        
#---------------------------------------------#
def MOD(parameters):
    try:
        variable=parameters[0]
        variable_val,value_val=get_val(parameters)
        if variable in variables:
            answer=variable_val%value_val
            variables[variable]=answer
            return (f"{variable}={answer}")
        else:
            output.append(answer)
            return (f"{variable_val}/{value_val}={answer}")
    except ZeroDivisionError:
        raise ZeroDivisionError(f"you are diving by zero")
    except:
        raise ArithmeticError(f"invalid syntax {program_index+1}")    
#-----------ADD-SUBTRACT-MULTIPLY----#

#------END----------#
def END(parameters):
    return (f"finished running program")
#------END----------# 

#-----------LOCATION-------#      
def LOC(parameters):
    return (locations[parameters[0]])
#-----------LOCATION-------#

#-----------------JUMP------------#
def JUM(parameters):
    global program_index
    program_index=0
    loco=parameters[0]
    if loco in locations:
        program_index+=locations[loco]-1
    else:
        raise LookupError("can not jump to location because it does not exist")
    #print ("JUM",program_index) testing
#-----------------JUMP------------#

#------------IF--------------------#
def IF(parameters:tuple):
    operator=parameters[1]
    variable_1 = variables.get(parameters[0], parameters[0])
    variable_2 = variables.get(parameters[2], parameters[2]) 
    if (operator_dict[operator](variable_1,variable_2)):
        JUM((parameters[4],""))
    else:
        return 
#------------IF--------------------#

#--------------DBUG------------------------------#
def DBUG(parameters):
    list_code=read_code()
    if "SDBUG" in locations and "EDBUG" in locations:
        print ("==============RUNNING DEBUG==============")
        for index in range(locations["SDBUG"],locations["EDBUG"]):
            value=list_code[index]
            output_d=excute(value)
            print (f"line: {" ".join(value)}, output: {(output_d)}")
        print ("===========FINISHED RUNNING DEBUG===========")
        return
    else:
        print ("SDBUG OR EDBUG DO NOT EXIST")
#--------------DBUG------------------------------#

#---------VECTOR-CLASS------#
class Vector():
    def __init__(self,raw):
        self.data=raw.strip("|").split(",")
        self.access=self.data
    def add(self,value):
        if value!="":
            self.data.append(f" {value}")
        else:
            raise ValueError("could not add the value")
    def remove(self,value):
        self.data.remove(value)
        self.data=(",".join(self.data))
    def get_v(self):
        return (f"|{','.join(self.data)}|")
    def __str__(self):
        return (f"|{','.join(self.data)}|")
#---------VECTOR-CLASS------#

#---------LIST-BETA---------#
def LST(parameters):
    variable=parameters[0]
    value=parameters[1]
    if variable.startswith("<") and variable.endswith(">"):
        variables[variable]=Vector(f"|{value}|")
    return (f"variable: {variable}={variables[variable]}")
#-------ALST-BETA----------#
def ALST(parameters):
    variable=parameters[0]
    value=parameters[1]
    if variable in variables and isinstance(variables[variable], Vector):
        variables[variable].add(value)
    return (f"output: {variables[variable]}")
#-------ALST-BETA----------#

#---------RLST-BETA--------#
def RLST(parameters):
    variable=parameters[0]
    value=parameters[1]
    if variable in variables:
        variables[variable].remove(value)
    return (f"output: {variables[variable]}")
#---------RLST-BETA--------#

#--------PRE-START---------------#
def read_code():
    program=[]
    code=[]
    with open("code_file.txt") as code_file:
        for line in code_file:
            if line!="":
                program.append(line.strip())
        for lines in program:
            code.append(tuple(lines.split(" ")))
        for index,line in enumerate(program):
            if "LOC" in line:
                line=line[line.find(" ")+1:].strip()
                locations[line]=index
    return tuple(code)
#--------PRE-START---------------#

#----------Globals-------------#
variables={}
program=[]
syntax_commands={"MOV":MOV,"PRINT":printER,"ADD":ADD,
"SUB":SUB,"MUL":MUL,"DIV":DIV,"END":END,
"LOC":LOC,"JUM":JUM,"IF":IF,
"MOD":MOD,"DBUG":DBUG,"LST":LST,"ALST":ALST,"RLST":RLST}
output=[]
program_index=0
locations={}
#prim_amount=0
operator_dict={"<":lt,"<=":le,">":gt,">=":ge,"==":eq,"!=":ne}
#----------Globals-------------#


#-----------RUN-------------#
def run():
    global program_index
    list_code=read_code()
    while program_index<len(list_code):
        if list_code[program_index]=="END":
            print ("finished running program")
            return list_code
        excute(list_code[program_index])
        program_index+=1
    print ("finished running program")
    return list_code
#-----------RUN-------------#

#----------EXCUTE-----------#
def excute(code_line):
    cmd=code_line[0]
    parameters=tuple(code_line[1:])
    #print (parameters)
    edited_paramters=Classer(parameters)
    if cmd!="" and cmd in syntax_commands:
        return syntax_commands[cmd](edited_paramters)
    else:
        return ("invalid syntax")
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
        elif things.startswith('|') and things.endswith('|'):
            accesed_code_line.append(Vector(things))
        else:
            accesed_code_line.append(str(things))
    return tuple(accesed_code_line)
#------OBJECT--TYPE----------------#

#----------START------------#
def start():
    with open("code_file.txt","w") as code_file:
        code_file.write("")
#----------START------------#
def main():
    with open("code_file.txt","r") as code_file:
        read=code_file.read()
    if read=="":
        print (shell())
    else:
        return run()
main()