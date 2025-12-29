import  numpy as np

def main():
    data = np.loadtxt("day_1_input.txt", dtype=str)
    data_list = data.tolist()
    current = 50    # starts at 50
    cardinality = 100   # 0 - 99
    zero_count = 0

    for i in range(len(data_list)):
        rotation = data_list[i]
        direction = rotation[:1]  # first character denotes the direction, right or left for positive and negative

        if direction == "L":
            sign = -1
        else:
            sign = 1

        change = int(rotation[1:]) * sign
        remainder = (current + change) % cardinality  # remainder equation for arithmetic on a circle

        if remainder == 0:
            zero_count += 1

        current = remainder

    print("Password: " + str(zero_count))

if __name__ == '__main__':
    main()