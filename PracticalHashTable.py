class HashTable:
    
    def __init__(self, size=7):
        self.size = size
        self.table = [None] * size
        self.DELETED = "DELETED" 

    def _hash_function(self, key):
        return key % self.size

    def insert(self, key):
        index = self._hash_function(key)
        
        for i in range(self.size):
            current_index = (index + i) % self.size
            
            if self.table[current_index] is None or self.table[current_index] is self.DELETED:
                self.table[current_index] = key
                print(f"Inserted key {key} at index {current_index}.")
                return
            
            elif self.table[current_index] == key:
                print(f"Key {key} already exists at index {current_index}. Skipping insertion.")
                return

        print(f"Cannot insert key {key}. Hash table is full.")

    def search(self, key):
        index = self._hash_function(key)
        
        for i in range(self.size):
            current_index = (index + i) % self.size
            
            if self.table[current_index] is None:
                print(f"Search for {key}: Not found.")
                return None
            
            if self.table[current_index] == key:
                print(f"Search for {key}: Found at index {current_index}.")
                return current_index
            
        print(f"Search for {key}: Not found (checked all slots).")
        return None

    def delete(self, key):
        index = self._hash_function(key)
        
        for i in range(self.size):
            current_index = (index + i) % self.size
            
            if self.table[current_index] is None:
                print(f"Delete key {key}: Not found.")
                return

            if self.table[current_index] == key:
                self.table[current_index] = self.DELETED
                print(f"Successfully deleted key {key} from index {current_index}.")
                return
                
        print(f"Delete key {key}: Not found.")

    def display(self):
        print("\n--- Current Hash Table State ---")
        for i, item in enumerate(self.table):
            print(f"[{i}]: {item}")
        print("------------------------------")

# ------------------------------
## Example Usage

TABLE_SIZE = 7
ht = HashTable(size=TABLE_SIZE)

print("--- Insertion Operations ---")
ht.insert(15) 
ht.insert(22) 
ht.insert(1)   
ht.insert(8)   
ht.insert(49)  
ht.insert(10)  

ht.display()

print("\n--- Search Operations ---")
ht.search(22) 
ht.search(49) 
ht.search(99) 

print("\n--- Delete Operation ---")
ht.delete(22) 
ht.display()

print("\n--- Search After Deletion ---")
ht.search(1) 
ht.search(22)