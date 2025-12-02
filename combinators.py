'''
Parse and evaluate combinator expresion strings of this form:
    "SK(I)I..."
    "IK"
    "S"
    "(S)(K((KI)I)II)II"
    etc.

_________________________________________________________________________________________

Start by parsing based on parenthesis, generating a list like this:
    "SK(II(KI))" -> ['S', 'K', ['I', 'I', ['K', 'I']]]

Then execute with left associativity until not reducible based on the following:
    Ix        -> x
    Kxy       -> x
    Sxyz      -> xz(yz)

    * Where x, y, z are combinators/list of combinator expressions.
    * To be evaluated, all required arguments must exist.

_________________________________________________________________________________________

Use:
    python3 combinators.py "IKIS"

    or

    python3 combinators.py -f input.txt

    outputs the result after maximum legal reductions

'''


import sys

def seperate_by_parenthesis(exp: str):
    '''
    Turn exp str to list[str, list[..str]] based on parenthesis
    '''
    paren_stack = []
    parsed_exp = []
    paren_count = 0
    for i, let in enumerate(exp):
        if let == '(':
            paren_count += 1
            # only worry about first open paren, since we parse recursively
            if paren_count == 1:
                paren_stack.append(i)
        elif let == ')':
            paren_count -= 1
            # if out of paren block, we can recursively parse the sub exp
            if paren_count == 0:
                start_ind = paren_stack.pop()
                sub_exp = exp[start_ind+1:i]
                # recursively parse sub expression then add it to parsed_exp
                res = seperate_by_parenthesis(sub_exp)
                parsed_exp.extend([res])
        elif paren_count == 0:
            # let without parenthesis, just append it
            parsed_exp.append(let)

    return parsed_exp

# turn single element lists tp items -> [['S'], 'I'] -> ['S', 'I']
def reduce_parenthesis(exp_list: list):
    for i, item in enumerate(exp_list):
        if not isinstance(item, list):
            continue
        if len(item) == 1: # replace size 1 list with just the item
            exp_list[i] = item[0]
            continue
        # recursively parse
        reduce_parenthesis(item)

            

def execute_exp(exp: str):
    while True:
        let = exp[0]
        if let == 'S':
            # there must be at least three more combinators
            if len(exp)-i > 3:
                # do substitution
                new_start = exp[i+1] + exp[i+3] + exp[i+2] + exp[i+3]
                print("reached")
                print(f"{new_start}")
                continue
        elif let == 'K':
            # must be at least 2 more combinators
            if len(exp)-i > 2:
                new_start = exp[i+2]
                continue
        elif let == 'I':
            # at least 1 more 
            if len(exp)-i > 1:
                new_start = exp[i+1]
                continue

        print("Cannot continue evalutation")
        break

def execute_parsed_exp(exp_list: list):
    made_change = False
    while True:
        val = exp_list[0]
        print(f"exp_list: {exp_list}")
        if isinstance(val, list):
            new_sub_exp = execute_parsed_exp(val)
            new_sub_exp.extend(exp_list[1:])
            exp_list = new_sub_exp
            continue # we will handle these recursively in next step, for now just apply raw Combinators
        # just remove first char
        if val == 'I':
            # at least one additional char to run
            if len(exp_list) - 1 > 0:
                #sleep(1)
                exp_list = exp_list[1:]
                made_change = True
                #print(exp_list)
        elif val == 'K':
            # at least two additional exp to run
            if len(exp_list) - 2 > 0:
                new_exp_list = [exp_list[1]]
                new_exp_list.extend(exp_list[3:])
                exp_list = new_exp_list
                made_change = True
                #print(exp_list)
        elif val == 'S':
            # at least three additional exp to run
            if len(exp_list) >= 4:
                new_exp_list = [exp_list[1]]
                new_exp_list.append(exp_list[3])
                new_exp_list = [new_exp_list]
                exp2 = [exp_list[2]]
                exp2.append(exp_list[3])
                new_exp_list.append(exp2)
                new_exp_list.extend(exp_list[4:])
                exp_list = new_exp_list
                made_change = True
                #print(exp_list)
        if not made_change:
            break
        made_change = False;

    return exp_list

def verify_parenthesis(str_exp):
    count_open = 0
    for let in str_exp:
        if let == '(':
            count_open += 1
        elif let == ')':
            count_open -= 1
            if count_open < 0:
                return False
    if count_open != 0:
        return False
    return True

def print_instructions():
    print('''

Use:
    python3 combinators.py "S(KS)Kxyz"

    or

    python3 combinators.py -f input.txt

    outputs the result after maximum legal reductions
            ''')
    

if __name__ == "__main__":
    args = sys.argv[1:]
    if len(args) == 0:
        print("Error, incorrect number of args.")
        print_instructions()
    else:
        str_exp = ""
        if args[0] == '-h':
            print_instructions()
        elif args[0] == '-f':
            if len(args) != 2:
                print("Error, incorrect usage of -f.")
                print_instructions()
            else:
                try:
                    with open(args[1]) as f:
                        str_exp = f.readline().strip()
                except:
                    print("Input file not found.")

        else:
            if len(args) != 1:
                print("Error, incorrect usage.")
                print_instructions()
            str_exp = args[0]

        print("input: " + str_exp)
        if not verify_parenthesis(str_exp):
            print("Invalid use of parenthesis.")
        else:
            parsed = seperate_by_parenthesis(str_exp)
            reduce_parenthesis(parsed)
            res = execute_parsed_exp(parsed)
            print("result: " + str(res))


#a = seperate_by_parenthesis("S(KS)Kxyz")
#reduce_parenthesis(a)
#print(a)
#b = execute_parsed_exp(a)
#print(b)

