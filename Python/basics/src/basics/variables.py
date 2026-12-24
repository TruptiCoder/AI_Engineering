import logging

logging.basicConfig(
    level=logging.DEBUG, 
    format="%(asctime)s | %(levelname)s | %(message)s", datefmt="%H:%M:%S"
)

def show_variables():
    print("Learning python variables.")

def print_variables():
    print("a = 5 here a is variable.")

# Lists, tuples, sets and dictonaries

test_list = [1, 2] # ordered, mutable and duplicates allowed
test_tuple = (1, 2) # ordered, immutable and duplicates allowed
test_set = {1, 2} # unordered, mutable and no duplicates allowed
test_dict = {"a": 1} # insertion order, mutable and uniqe keys


nums = [3, 1, 2]; logging.info(nums)

nums.append(4); logging.debug(nums)
nums.extend([5, 6]); logging.debug(nums)
nums.insert(0, 9); logging.debug(nums)
nums.pop(); logging.debug(nums)
nums.remove(9); logging.debug(nums)
new_nums = sorted(nums, reverse=True); logging.debug(f"new_nums={new_nums}")
print(nums[1:3])
print(nums[::-1])
print(nums[-1])

point = (10, 20)
x, y = point
logging.debug(f"x = {x}, y = {y}")

first, *rest = [1, 2, 3]
logging.debug(f"first = {first}, rest = {rest}")

one = (1, )
logging.debug(one)

a, b = {1, 2, 3}, {3, 4}
logging.debug(f"a = {a}, b = {b}")

print(f"union = {a | b}, intersection = {a & b}, difference = {a - b}, symmetric = {a ^ b}")

empty = set() # {} is empty dict so for empty set
logging.debug(empty)

d = {"name": "Asha", "age": 30}
print(d.get("city", "NA"))
d["city"] = "Mumbai"
logging.debug(d)
d.setdefault("tags", []).append("dev")
logging.debug(d)

for k, v in d.items():
    ...

merged = d | {"age": 31}
logging.debug(merged)
d.pop("age", None)
logging.debug(d)