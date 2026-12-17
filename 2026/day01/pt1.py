import sys

def main(input_file_path: str = "./example-input.txt"):
    with open(input_file_path, "r") as input_file:
        input = input_file.readlines()
        # print(f"input: {input}")
        # Naive approach
        input_counts = dict()
        for line in input:
            trimmed = line.strip()
            curr_count = input_counts.get(trimmed)
            if curr_count:
                input_counts[trimmed] = curr_count + 1
            else:
                input_counts[trimmed] = 1
        top_three = dict()
        for key, value in input_counts.items():
            if len(top_three) < 3:
                top_three[key] = value
            elif value > min(top_three.values()):
                min_val = min(top_three.values());
                for top_key, top_value in top_three.items():
                    if min_val == top_value:
                        top_three.pop(top_key)
                        top_three[key] = value
                        break
    keys = list(top_three.keys())
    print(f"3 most common IDs: {keys}")
    product = int(keys[0]) * int(keys[1]) * int(keys[2])
    print(f"product: {product}")

    return


if __name__ == "__main__":
    if (args_count := len(sys.argv)) > 2:
        print(f"Too many args, expected one, got {args_count - 1}")
    elif args_count < 2:
        print(f"No input file path supplied, using './example-input.txt'")
        main()
    else: 
        main(sys.argv[1])
