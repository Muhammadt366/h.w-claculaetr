

def calculate_metrics(numbers):
    if not numbers:
        return "No numbers provided."

    total_sum = sum(numbers)
    

    difference = numbers[0]
    for num in numbers[1:]:
        difference -= num
        
    # 3. Calculate Product
    product = 1
    for num in numbers:
        product *= num
        
    # 4. Calculate Average
    average = total_sum / len(numbers)
    
    return {
        "Sum": total_sum,
        "Difference": difference,
        "Product": product,
        "Average": average
    }

try:
    user_input = input("Enter numbers separated by spaces: ")
    num_list = [float(x) for x in user_input.split()]
    
    if num_list:
        results = calculate_metrics(num_list)
        print("\n--- Results ---")
        for key, value in results.items():
            print(f"{key}: {value}")
    else:
        print("Please enter at least one number.")
except ValueError:
    print("Invalid input! Please enter numbers only.")
