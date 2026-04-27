def validate_input(user_input):
    if not user_input or len(user_input.strip()) < 3:
        return False, "Input too short or empty."
    return True, ""

def check_results(results):
    if len(results) == 0:
        return False, "No matching songs found."
    return True, ""