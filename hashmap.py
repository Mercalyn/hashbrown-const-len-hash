import math

class HashMap:
    """
    HashMap implements a hash/dict-like ADT within a list/arr
    System values int:
    -1: empty from start slot
    -2: empty not from start
    
    otherwise User values insert as a tuple(key, value)
    """
    
    def __init__(self):
        self.clear()
    
    def hash_brown(self, 
        input: str|int, 
        restrict_to: int = 62, 
        length_hash: int = 8,
        linear_int_mode: bool = False,
    ) -> str:
        """
        Return string hash based on input.
        See HASH LOOP for hash deets, will create unique but consistent hashes
        based on input. Small changes in input should result in wildly different
        hashes.
        
        restrict_to restricts variability from 0 to (restrict_to - 1) in letterspace
        ex. restrict_to=12 will variablate from 0-9, and A-C
        ex. restrict_to=62 (default) has max letterspace
        ex. restrict_to=64 has max letterspace capping at 62
        
        length_hash will guarantee a certain string length (def: 8)
        ex. length_hash=5 >>> "a7oZY"
        max length: 240
        
        linear_int_mode 
        True will bypass conversion to letterspace and return int: 0 -> (restrict_to - 1)
        True will also bypass length_hash arg
        def: False = str mode
        
        enjoy your breakfast
        """
        def convert_char(value: int) -> str:
            """Convert a 0-61 value to 0-9, a-z, A-Z"""
            if value >= 62: raise ValueError(f"convert_char() has 61 limit, val was:{value}")
            # print(f"{value}")
            
            if value > 35: # lowercase
                return chr(value + 61)
            elif value > 9: # uppercase
                return chr(value + 55)
            return str(value) # otherwise it is its' digit, stringified
        
        # char testing
        # [print(convert_char(x)) for x in range(62)]
        
        
        # -------- TYPECHECKING --------
        if isinstance(input, int): input = str(int)
        if not isinstance(input, str): raise TypeError(f"hash_brown() must be given type: int|str, was given {type(input)}")
        ascii_arr = [ord(c) for c in input] # str "ab" -> int [97, 98]
        
        
        # -------- HASH SETUP --------
        # sine reversal: num of letters before the sin function reverses 
        # lowering this value will cause higher difference from small changes
        SINE_REVERSAL = 1 # good vals=1, 4, .2
        EXPLOSION_AMT = 40 # def=40 # max value to multiply ascii into 
        SUM_REVERSAL = 3 # every x sums it will modulo to keep number from getting too big
        length_hash = min(length_hash, 240) # this is capped to prevent huge multiplications
        
        
        # -------- HASH LOOP --------
        fhash = "" # fhash will be str length of hash overall (only for str mode)
        for x_hash in range(length_hash):
            
            fsum = 0 # fsum is some outer-trackable sum that rolls over from 0-7880
            for i, _ in enumerate(ascii_arr):
                """
                The hash has 2 components: 
                x_rollover which helps roll over to new char sets if the length_hash[i] 
                or length of input changes
                --
                and sinex (sine exploded) which simultaneously explodes the inputs
                so small changes make amplified outputs, and also caps the multiplication
                at some reasonable number
                """
                x_rollover = ascii_arr[i] * x_hash * len(ascii_arr)
                sinex = abs(math.sin(i / SINE_REVERSAL) * EXPLOSION_AMT + x_rollover)
                
                # multiply ascii with sinex
                multex = math.floor(ascii_arr[i] * sinex)
                # print(f"{sinex}--{multex}")
                
                # send to sum
                fsum += multex
                
                # check if index is beyond reversal
                if i % SUM_REVERSAL == 0:
                    # helps to keep biggest number to a manageable size
                    fsum = fsum % 7880
                # print(f"{fsum}")
        
            # here fsum will be a fairly unique output
            
            if not linear_int_mode: # str mode
                # track restrictions:
                restrict_mod = min(62, restrict_to)
                
                # finally, we have 62 total chars to assign or lower if restrictions
                fhash += convert_char(fsum % restrict_mod)
            
        if not linear_int_mode: # str mode
            return fhash
        else: # linear int mode
            return fsum % restrict_to
    
    def index_of(self, key: str|int|float) -> int:
        """Returns index of key, -1 if not found"""
        # print(f"index_of({key})")
        
        looking = True
        nonce = 0 # random input in addition to key to help rehash when occupied bucket
        while looking:
            # hash key based on self.total_cap
            hs = self.hash_brown(
                input=str(key) + str(nonce),
                restrict_to=self.total_cap,
                linear_int_mode=True
            )
            # print(f"\tattempt hash:{hs}--nonce:{nonce}")
            
            """
            Type at position indicates what it is:
            all straight ints -1, -2 are system inputs
            user inputs are inserted as tuple(str|int|float, str|int|float)
            Finding in particular must also check that straight
            int == -1, since -2 means have had a key in it before
            """
            inner_item = self.hmap[hs]
            if isinstance(inner_item, tuple): # has an item
                if inner_item[0] == key: # is key
                    return hs
                
                # otherwise is not key: keep looking
                nonce += 1
            
            else: # has system value
                if inner_item == -1: # empty from start: can stop looking
                    return -1
                
                # otherwise not empty from start: keep looking
                nonce += 1
            
            # backup exit loop, nonce is 2x > length of hashmap
            if nonce > (self.total_cap * 2): # : stop looking
                return -1
    
    def find(self, key: str|int|float) -> str|int|float:
        """Returns the value stored at key location"""
        # print(f"find({key}) -> ", end="")
        
        iof = self.index_of(key) # index of
        if iof == -1: # not found
            raise KeyError(f"Key:{key} was not in map!")
        else: # found
            return self.hmap[iof][1] # return item
    
    def insert(self, key: str|int|float, value: str|int|float):
        """Insert key, value into map"""
        # print(f"insert({key}:{value}):")
        
        
        # -------- INSERTION LOOP --------
        slotted = False # slotted True = current hash found unoccupied bucket
        nonce = 0 # random input in addition to key to help rehash when occupied bucket
        while not slotted:
            # hash key based on self.total_cap
            hs = self.hash_brown(
                input=str(key) + str(nonce),
                restrict_to=self.total_cap,
                linear_int_mode=True
            )
            # print(f"\tattempt hash:{hs}--nonce:{nonce}")
            
            """
            Type at position indicates what it is:
            all straight ints -1, -2 are system inputs
            user inputs are inserted as tuple(str|int|float, str|int|float)
            """
            if isinstance(self.hmap[hs], int): # valid to insert
                self.hmap[hs] = (key, value)
                slotted = True
                # print(f"\thmap after insert:{self.hmap}")
            
            else: # not valid to insert: increment nonce and try again
                nonce += 1
        
            # catch too many attempts
            if nonce > (self.total_cap * 1.5): # insertion attempts are 1.5x over the length of capacity
                # print(f"\ttoo many attempts.. doubling..")
                slotted = True # stop this loop
                self.double_map() # double cap
    
    
        # -------- LOAD FACTOR --------
        # >= .8 means double capacity and rehash
        lf = self.occupied() / self.total_cap
        # print(f"\tlf:{lf:.2f}")
        if lf >= .8:
            # print(f"\tload factor too high, doubling..")
            self.double_map()
    
    def double_map(self):
        """Double map size and rehash all elements into new map"""
        # print(f"double_map():")
        obj_arr = [] # list of all valid objects needing re-homing, also temp store while renewing hmap
        for hm in self.hmap:
            if isinstance(hm, tuple): # valid key entry
                obj_arr.append(hm)
        # print(f"\tobjs to re-home:{obj_arr}")
        
        # resize total = 2c - 1, c = old capacity
        self.total_cap = (self.total_cap * 2) - 1
        self.hmap = [-1] * self.total_cap
        
        # re-home
        for o_key, o_val in obj_arr:
            self.insert(o_key, o_val)
            
        # print(f"~~hmap after double:{self.hmap}")
    
    def remove(self, key: str|int) -> bool:
        """
        Remove key and value from map
        No matches = do nothing
        Does not rehash table after deleting
        
        Returns True if found, False otherwise
        """
        print(f"remove({key}) -> ", end="")
        
        # find self
        iof = self.index_of(key) # index of
        print(f"\thave index:{iof}")
        
        if iof == -1: # did not find item
            return False
        else: # otherwise remove
            self.hmap[iof] = -2 # 
            print(f"\thmap:{self.hmap}")
            return True
    
    def clear(self):
        """Empty hashmap, reset capacity to 7"""
        self.total_cap = 7
        self.hmap = [-1] * self.total_cap # init with 7 slots
    
    def capacity(self) -> int:
        """Return number of current buckets in map"""
        return self.total_cap
    
    def occupied(self) -> int:
        """Return number of occupied buckets"""
        sum = 0
        for hm in self.hmap:
            if isinstance(hm, tuple): sum += 1
        return sum
    
    def keys(self) -> list:
        """Return list of keys currently in map"""
        key_arr = []
        for hm in self.hmap:
            if isinstance(hm, tuple): # valid key entry
                key_arr.append(hm[0])
        return key_arr
    
    # aliases
    set = insert
    size = occupied
    get = find