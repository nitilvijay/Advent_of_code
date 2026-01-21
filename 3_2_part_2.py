f = open("3_input.txt", "r")
input_lines = f.read().split('\n')

total = 0

for line in input_lines:
    if not line:  # Skip empty lines
        continue
    
    num = ""
    remaining = line
    digits_needed = 12  # We need to select 12 digits
    
    while len(num) < digits_needed:
        # How many more digits do we need after this one?
        digits_left_to_pick = digits_needed - len(num) - 1
        
        # We can look at the first (len(remaining) - digits_left_to_pick) characters
        # to ensure we have enough digits left
        search_window = len(remaining) - digits_left_to_pick
        
        if search_window <= 0:
            # Just take all remaining digits
            num += remaining
            break
        
        # Find the maximum digit in this window
        window = remaining[:search_window]
        max_digit = max(window)
        max_index = window.index(max_digit)
        
        # Add this digit to our result
        num += max_digit
        
        # Remove everything up to and including the selected digit
        remaining = remaining[max_index + 1:]
    
    print(f"{line} -> {num}")
    total += int(num)

print(f"\nTotal: {total}")