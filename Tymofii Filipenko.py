def to_infix(expr):
    operators = {"+", "-", "*", "/"}
    c = []
    for word in expr.split():
        if word in operators:
            b = c.pop()
            a = c.pop()
            c.append(f"( {a} {word} {b} )")
        else:
            c.append(word)
    return c.pop()

#print(to_infix(" 1 2 * "))
#print(to_infix(" 1 2 * 3 + "))
#print(to_infix("1 2 3 * +"))
#print(to_infix("1"))

def to_postfix(expr):
    operators = {"+", "-", "*", "/"}
    res = []
    c = []
    for word in expr.split():
        if word == "(":
            continue
        elif word == ")":
            res.append(c.pop())
        elif word in operators:
            c.append(word)
        else:
            res.append(word)
    return " ".join(res)
            
#print(to_postfix("1"))
#print(to_postfix(" ( 1 + 2 ) "))
#print(to_postfix("( 10 * ( 1 + 2 ) )"))
#print(to_postfix("( ( 10 + 1 ) * ( 2 / 3 ) )"))
