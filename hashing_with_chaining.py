import random
import time


class HashTable:


    def __init__(self, size=10):

        self.size = size

        self.table = [
            []
            for _ in range(size)
        ]

        self.elements = 0



    # Universal hashing style function

    def hash_function(self,key):

        a = random.randint(
            1,
            self.size-1
        )

        b = random.randint(
            0,
            self.size-1
        )

        return (
            (a*hash(key)+b)
            % self.size
        )



    # Insert key-value pair

    def insert(self,key,value):

        index = self.hash_function(key)


        for item in self.table[index]:

            if item[0] == key:

                item[1] = value

                return


        self.table[index].append(
            [key,value]
        )

        self.elements += 1



    # Search

    def search(self,key):

        index = self.hash_function(key)


        for item in self.table[index]:

            if item[0] == key:

                return item[1]


        return None



    # Delete

    def delete(self,key):

        index = self.hash_function(key)


        for item in self.table[index]:

            if item[0] == key:

                self.table[index].remove(item)

                self.elements -= 1

                return True


        return False



    # Load factor

    def load_factor(self):

        return self.elements/self.size



# ============================================================
# Testing Hash Table
# ============================================================


hash_table = HashTable(20)



# Insert values

for i in range(100):

    hash_table.insert(
        f"key{i}",
        i
    )



print(
    "Load Factor:",
    hash_table.load_factor()
)



# Search test

start=time.perf_counter()

print(
    "Search Result:",
    hash_table.search("key50")
)

end=time.perf_counter()


print(
    "Search Time:",
    end-start
)



# Delete test

print(
    "Delete Status:",
    hash_table.delete("key50")
)


print(
    "New Load Factor:",
    hash_table.load_factor()
)
