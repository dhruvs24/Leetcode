def getMax(operations):
    stack = []
    max_stack = []
    result = []
    for op in operations:
        if op.split()[0] == '1':
            current = int(op.split()[1])
            stack.append(current)
            if not max_stack or current >= max_stack[-1]:
                max_stack.append(current)
            
        if op == '2':
            if stack:
                top = stack.pop()
                if top == max_stack[-1]:
                    max_stack.pop()
                
        if op == '3':
            if max_stack:
                result.append(max_stack[-1])
            
    return result