def tokenize(filename):
    # Simple tokenizer for .rbc files
    tokens = []
    
    with open(filename, 'r') as file:
        content = file.read()
    
    # Split into lines and remove empty ones
    lines = [line.strip() for line in content.split('\n') if line.strip()]
    
    for line in lines:
        # Skip comment lines
        if line.startswith('#'):
            continue
        # Split line into words
        words = line.split()
        for word in words:
            tokens.append(word.upper())
    
    return tokens