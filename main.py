ENTRY = "I color-coded the recovery plan so beautifully you praised it Friday and forgot the work was still missing."
assert 90 <= len(ENTRY.encode()) <= 130
assert ENTRY.count(".") == 1

if __name__ == "__main__":
    print(ENTRY)
