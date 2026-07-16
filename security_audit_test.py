import sys
sys.path.insert(0, '.')
from src.transform import filter_by, map_fields, convert_type, pipeline

print('=== TEST 1: map_fields key collision ===')
data = [{'a': 1, 'b': 2}]
result = map_fields(data, {'a': 'x', 'b': 'x'})
print(f'Input: {data}')
print(f'Result: {result}')
print(f'PROBLEM: key "b" value silently lost on collision')

print()
print('=== TEST 2: convert_type with eval ===')
data = [{'val': 'print(1)'}]
try:
    result = convert_type(data, 'val', eval)
    print(f'Result type: {type(result[0]["val"])}')
    print(f'PROBLEM: eval accepted as target_type - arbitrary code exec risk')
except Exception as e:
    print(f'Exception: {e}')

print()
print('=== TEST 3: pipeline identity ===')
data = [{'a': 1}]
result = pipeline(data)
print(f'result is data: {result is data}')
print(f'RISK: same object returned, mutations affect original')

print()
print('=== TEST 4: convert_type with class constructors ===')
class Exploit:
    def __init__(self, x):
        print(f'EXPLOIT: called with {x!r}')
        return x

data = [{'v': 'sensitive'}]
result = convert_type(data, 'v', Exploit)
print(f'PROBLEM: arbitrary class constructors accepted')

print()
print('=== TEST 5: filter_by returns original references ===')
data = [{'a': 1}]
result = filter_by(data, 'a', 1)
print(f'result[0] is data[0]: {result[0] is data[0]}')
print(f'PROBLEM: filter_by returns references to original records')

print()
print('=== TEST 6: pipeline mutability ===')
data = [{'a': 1}]
result = pipeline(data)
result[0]['a'] = 999
print(f'Original data after mutating result: {data}')
print(f'PROBLEM: mutating pipeline output mutated original input')
