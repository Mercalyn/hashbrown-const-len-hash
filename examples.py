from hashmap import HashMap


# ------------------------------------------------
# hashmap testing & examples
hmt = HashMap()

# produces 8 char full hash (62 refers to full character set)
a = hmt.hash_brown("fellow", restrict_to=62, length_hash=8)
print(a)
# >>> "iEOScgqu"

# should produce completely different hash
print(f"{hmt.hash_brown("fellows", restrict_to=62, length_hash=8)}")
# >>> "LUYcaeim"

# produces 0-6 restricted hash, 12 char
print(f"{hmt.hash_brown("fellows", restrict_to=7, length_hash=12)}")
# >>> "660145603451"

# produces 0-9 + A-C restricted hash, 8 char
print(f"{hmt.hash_brown("snake-charmer", restrict_to=12, length_hash=8)}")
# >>> "852B0963"

# hash creates same result
b = hmt.hash_brown("fellow", restrict_to=62, length_hash=8)
print(a == b) # >>> True

# linear int mode
# range of [0, restrict_to - 1]
# useful for inserting into your own hash tables
c = hmt.hash_brown("abb", restrict_to=6, linear_int_mode=True)
print(c) # >>> 5

# ------------------------------------------------
# type input and insert tests
hmt.set("78", "abcd")
hmt.insert(5, 5.5)
"""
hmt.insert(10, 5.5) # occupies slot of "78"
hmt.insert(78, 5.5)
hmt.insert(78, 5.5)
hmt.insert(78, 5.5)
hmt.insert(7.8, 5.5)
hmt.insert(78, 5.5) # should catch too many attempts to insert and double hashmap
print(f"{hmt.keys()}")
"""

# rem and find
"""
print(f"fnd: {hmt.find(78)}") # not found, must be exactly as input
print(f"fnd: {hmt.find("78")}")
print(f"fnd: {hmt.index_of(10)}")
print(f"iof: {hmt.index_of("78")}")
print(f"fnd: {hmt.find("78")}")
print(f"rm: {hmt.remove("78")}")
print(f"rm: {hmt.remove(10)}")
hmt.insert(5, 5.5)
print(f"rm: {hmt.remove(5.5)}")
"""

# ------------------------------------------------
# doubling hash table size and reinsert
hmt.insert(7, "ll")
hmt.insert("okay", "fd")
hmt.insert("twice", 34)
"""
print(f"{hmt.find("twice")}")
hmt.remove("twice")
hmt.remove("78")
"""
hmt.double_map()
print(f"{hmt.hmap}")