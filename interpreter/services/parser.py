def parse_program(tokens):
    program = []
    pos = 0
    
    while pos < len(tokens):
        token = tokens[pos]
        
        if token == "LOOP":
            pos += 1
            if pos < len(tokens) and tokens[pos] == "INFINITE":
                pos += 1
            
            body = []
            while pos < len(tokens) and tokens[pos] != "END":
                if tokens[pos] == "IF":
                    pos += 1
                    if pos >= len(tokens):
                        break
                    
                    condition = tokens[pos]
                    pos += 1
                    
                    if_body = []
                    else_body = []
                    
                    # Parse IF body
                    while pos < len(tokens) and tokens[pos] != "END" and tokens[pos] != "ELSE":
                        if tokens[pos] == "IF":
                            # Parse nested IF
                            pos += 1
                            if pos >= len(tokens):
                                break
                            
                            nested_condition = tokens[pos]
                            pos += 1
                            
                            nested_if_body = []
                            nested_else_body = []
                            
                            # Parse  IF body
                            while pos < len(tokens) and tokens[pos] != "END" and tokens[pos] != "ELSE":
                                if tokens[pos] == "MOVE":
                                    nested_if_body.append(("MOVE",))
                                    pos += 1
                                elif tokens[pos] == "LEFT":
                                    nested_if_body.append(("LEFT",))
                                    pos += 1
                                elif tokens[pos] == "RIGHT":
                                    nested_if_body.append(("RIGHT",))
                                    pos += 1
                                elif tokens[pos] == "PICK":
                                    nested_if_body.append(("PICK",))
                                    pos += 1
                                elif tokens[pos] == "OPEN":
                                    nested_if_body.append(("OPEN",))
                                    pos += 1
                                elif tokens[pos] == "SET" and pos + 1 < len(tokens) and tokens[pos + 1] == "FLAG":
                                    nested_if_body.append(("SET_FLAG",))
                                    pos += 2
                                elif tokens[pos] == "CLEAR" and pos + 1 < len(tokens) and tokens[pos + 1] == "FLAG":
                                    nested_if_body.append(("CLEAR_FLAG",))
                                    pos += 2
                                elif tokens[pos] == "BREAK":
                                    nested_if_body.append(("BREAK",))
                                    pos += 1
                                else:
                                    pos += 1
                            
                            # Check for nested ELSE
                            if pos < len(tokens) and tokens[pos] == "ELSE":
                                pos += 1
                                while pos < len(tokens) and tokens[pos] != "END":
                                    if tokens[pos] == "MOVE":
                                        nested_else_body.append(("MOVE",))
                                        pos += 1
                                    elif tokens[pos] == "LEFT":
                                        nested_else_body.append(("LEFT",))
                                        pos += 1
                                    elif tokens[pos] == "RIGHT":
                                        nested_else_body.append(("RIGHT",))
                                        pos += 1
                                    elif tokens[pos] == "PICK":
                                        nested_else_body.append(("PICK",))
                                        pos += 1
                                    elif tokens[pos] == "OPEN":
                                        nested_else_body.append(("OPEN",))
                                        pos += 1
                                    elif tokens[pos] == "SET" and pos + 1 < len(tokens) and tokens[pos + 1] == "FLAG":
                                        nested_else_body.append(("SET_FLAG",))
                                        pos += 2
                                    elif tokens[pos] == "CLEAR" and pos + 1 < len(tokens) and tokens[pos + 1] == "FLAG":
                                        nested_else_body.append(("CLEAR_FLAG",))
                                        pos += 2
                                    elif tokens[pos] == "BREAK":
                                        nested_else_body.append(("BREAK",))
                                        pos += 1
                                    else:
                                        pos += 1
                            
                            if pos < len(tokens) and tokens[pos] == "END":
                                pos += 1
                            
                            if_body.append(("IF", nested_condition, nested_if_body, nested_else_body))
                        elif tokens[pos] == "MOVE":
                            if_body.append(("MOVE",))
                            pos += 1
                        elif tokens[pos] == "LEFT":
                            if_body.append(("LEFT",))
                            pos += 1
                        elif tokens[pos] == "RIGHT":
                            if_body.append(("RIGHT",))
                            pos += 1
                        elif tokens[pos] == "PICK":
                            if_body.append(("PICK",))
                            pos += 1
                        elif tokens[pos] == "OPEN":
                            if_body.append(("OPEN",))
                            pos += 1
                        elif tokens[pos] == "SET" and pos + 1 < len(tokens) and tokens[pos + 1] == "FLAG":
                            if_body.append(("SET_FLAG",))
                            pos += 2
                        elif tokens[pos] == "CLEAR" and pos + 1 < len(tokens) and tokens[pos + 1] == "FLAG":
                            if_body.append(("CLEAR_FLAG",))
                            pos += 2
                        elif tokens[pos] == "BREAK":
                            if_body.append(("BREAK",))
                            pos += 1
                        else:
                            pos += 1
                    
                    # Check for ELSE
                    if pos < len(tokens) and tokens[pos] == "ELSE":
                        pos += 1
                        while pos < len(tokens) and tokens[pos] != "END":
                            if tokens[pos] == "IF":
                                # Parse nested IF in ELSE
                                pos += 1
                                if pos >= len(tokens):
                                    break
                                
                                nested_condition = tokens[pos]
                                pos += 1
                                
                                nested_if_body = []
                                nested_else_body = []
                                
                                # Parse nested IF body
                                while pos < len(tokens) and tokens[pos] != "END" and tokens[pos] != "ELSE":
                                    if tokens[pos] == "MOVE":
                                        nested_if_body.append(("MOVE",))
                                        pos += 1
                                    elif tokens[pos] == "LEFT":
                                        nested_if_body.append(("LEFT",))
                                        pos += 1
                                    elif tokens[pos] == "RIGHT":
                                        nested_if_body.append(("RIGHT",))
                                        pos += 1
                                    elif tokens[pos] == "PICK":
                                        nested_if_body.append(("PICK",))
                                        pos += 1
                                    elif tokens[pos] == "OPEN":
                                        nested_if_body.append(("OPEN",))
                                        pos += 1
                                    elif tokens[pos] == "SET" and pos + 1 < len(tokens) and tokens[pos + 1] == "FLAG":
                                        nested_if_body.append(("SET_FLAG",))
                                        pos += 2
                                    elif tokens[pos] == "CLEAR" and pos + 1 < len(tokens) and tokens[pos + 1] == "FLAG":
                                        nested_if_body.append(("CLEAR_FLAG",))
                                        pos += 2
                                    elif tokens[pos] == "BREAK":
                                        nested_if_body.append(("BREAK",))
                                        pos += 1
                                    else:
                                        pos += 1
                                
                                # Check for nested ELSE
                                if pos < len(tokens) and tokens[pos] == "ELSE":
                                    pos += 1
                                    while pos < len(tokens) and tokens[pos] != "END":
                                        if tokens[pos] == "MOVE":
                                            nested_else_body.append(("MOVE",))
                                            pos += 1
                                        elif tokens[pos] == "LEFT":
                                            nested_else_body.append(("LEFT",))
                                            pos += 1
                                        elif tokens[pos] == "RIGHT":
                                            nested_else_body.append(("RIGHT",))
                                            pos += 1
                                        elif tokens[pos] == "PICK":
                                            nested_else_body.append(("PICK",))
                                            pos += 1
                                        elif tokens[pos] == "OPEN":
                                            nested_else_body.append(("OPEN",))
                                            pos += 1
                                        elif tokens[pos] == "SET" and pos + 1 < len(tokens) and tokens[pos + 1] == "FLAG":
                                            nested_else_body.append(("SET_FLAG",))
                                            pos += 2
                                        elif tokens[pos] == "CLEAR" and pos + 1 < len(tokens) and tokens[pos + 1] == "FLAG":
                                            nested_else_body.append(("CLEAR_FLAG",))
                                            pos += 2
                                        elif tokens[pos] == "BREAK":
                                            nested_else_body.append(("BREAK",))
                                            pos += 1
                                        else:
                                            pos += 1
                                
                                if pos < len(tokens) and tokens[pos] == "END":
                                    pos += 1
                                
                                else_body.append(("IF", nested_condition, nested_if_body, nested_else_body))
                            elif tokens[pos] == "MOVE":
                                else_body.append(("MOVE",))
                                pos += 1
                            elif tokens[pos] == "LEFT":
                                else_body.append(("LEFT",))
                                pos += 1
                            elif tokens[pos] == "RIGHT":
                                else_body.append(("RIGHT",))
                                pos += 1
                            elif tokens[pos] == "PICK":
                                else_body.append(("PICK",))
                                pos += 1
                            elif tokens[pos] == "OPEN":
                                else_body.append(("OPEN",))
                                pos += 1
                            elif tokens[pos] == "SET" and pos + 1 < len(tokens) and tokens[pos + 1] == "FLAG":
                                else_body.append(("SET_FLAG",))
                                pos += 2
                            elif tokens[pos] == "CLEAR" and pos + 1 < len(tokens) and tokens[pos + 1] == "FLAG":
                                else_body.append(("CLEAR_FLAG",))
                                pos += 2
                            elif tokens[pos] == "BREAK":
                                else_body.append(("BREAK",))
                                pos += 1
                            else:
                                pos += 1
                    
                    if pos < len(tokens) and tokens[pos] == "END":
                        pos += 1
                    
                    body.append(("IF", condition, if_body, else_body))
                
                elif tokens[pos] == "MOVE":
                    body.append(("MOVE",))
                    pos += 1
                elif tokens[pos] == "LEFT":
                    body.append(("LEFT",))
                    pos += 1
                elif tokens[pos] == "RIGHT":
                    body.append(("RIGHT",))
                    pos += 1
                elif tokens[pos] == "PICK":
                    body.append(("PICK",))
                    pos += 1
                elif tokens[pos] == "OPEN":
                    body.append(("OPEN",))
                    pos += 1
                elif tokens[pos] == "SET" and pos + 1 < len(tokens) and tokens[pos + 1] == "FLAG":
                    body.append(("SET_FLAG",))
                    pos += 2
                elif tokens[pos] == "CLEAR" and pos + 1 < len(tokens) and tokens[pos + 1] == "FLAG":
                    body.append(("CLEAR_FLAG",))
                    pos += 2
                elif tokens[pos] == "BREAK":
                    body.append(("BREAK",))
                    pos += 1
                elif tokens[pos] == "SWEEP":
                    body.append(("SWEEP",))
                    pos += 1
                elif tokens[pos] == "SHIFT-RIGHT":
                    body.append(("SHIFT_RIGHT",))
                    pos += 1
                elif tokens[pos] == "SHIFT-LEFT":
                    body.append(("SHIFT_LEFT",))
                    pos += 1
                else:
                    print(f"Syntax error, unknown token: '{token}'")
                    pos += 1
            
            if pos < len(tokens) and tokens[pos] == "END":
                pos += 1
            
            program.append(("LOOP", body))
        
        elif token == "MOVE":
            program.append(("MOVE",))
            pos += 1
        elif token == "LEFT":
            program.append(("LEFT",))
            pos += 1
        elif token == "RIGHT":
            program.append(("RIGHT",))
            pos += 1
        elif token == "PICK":
            program.append(("PICK",))
            pos += 1
        elif token == "OPEN":
            program.append(("OPEN",))
            pos += 1
        elif token == "SET" and pos + 1 < len(tokens) and tokens[pos + 1] == "FLAG":
            program.append(("SET_FLAG",))
            pos += 2
        elif token == "CLEAR" and pos + 1 < len(tokens) and tokens[pos + 1] == "FLAG":
            program.append(("CLEAR_FLAG",))
            pos += 2
        elif token == "SWEEP":
            program.append(("SWEEP",))
            pos += 1
        elif token == "SHIFT-RIGHT":
            program.append(("SHIFT_RIGHT",))
            pos += 1
        elif token == "SHIFT-LEFT":
            program.append(("SHIFT_LEFT",))
            pos += 1
        else:
            print(f"Syntax error, unknown token: '{token}'")
            pos += 1
    
    return program