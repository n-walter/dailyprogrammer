letters = [chr(i) for i in range(97,123)] # "a" to "z"

def generate_abacaba(how_many_levels: int) -> str:
    if how_many_levels == 1:
        return letters[0]
    
    lower_level = generate_abacaba(how_many_levels -1)
    return f"{lower_level}{letters[how_many_levels-1]}{lower_level}"

print(generate_abacaba(26))