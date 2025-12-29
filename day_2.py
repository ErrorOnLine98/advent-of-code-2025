import numpy as np

def main():
    data = np.loadtxt("day_2_input.txt", delimiter=",", dtype=str)
    data_list = data.tolist()
    twice_total = 0
    all_total = 0

    for i in range(len(data_list)):
        current_range = data_list[i]
        string_arr  = current_range.split("-")

        for id in range(int(string_arr[0]), int(string_arr[1]) + 1):
            id_str = str(id)

            # Check if string has exactly two repeating substrings (Part 1)
            if len(id_str) % 2 == 0:
                half = len(id_str) // 2  # If the string has an even length, it can be split evenly
                # Check if both halves are the same, if they are add to the total
                if id_str[:half] == id_str[half:]:
                    twice_total += id

            # Check if string has two or more repeating substrings by slicing and multiplying (Part 2)
            repeating = id_str in (id_str + id_str)[1:-1]
            if repeating:
                all_total += id

    print("Sum of all invalid IDs repeated exactly twice: " + str(twice_total)) # Part 1 answer
    print("Sum of all invalid IDs that repeat twice or more: " + str(all_total)) # Part 2 answer

if __name__ == '__main__':
    main()