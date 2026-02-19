"""
Dictionary is avaialble in python for implementing hash map so we dont need to write all this code for implementing hash map
we can just simply use dictionary
this code just demonstrate working of the dictionary


Note: there is no collision handling in this code
"""

class Hash_Table:
    def __init__(self) -> None:
        self.Max = 100
        self.arr = [None for i in range(0,self.Max)]
    def get_hash(self,key):
        h = 0
        for char in key:
            h += ord(char)
        return h%self.Max

    def __setitem__(self,key,val):
        h = self.get_hash(key)
        self.arr[h]=val

    def __getitem__(self,key):
        h = self.get_hash(key)
        return self.arr[h]

    def __delitem__(self,key,val):
        h = self.get_hash(key)
        self.arr[h]= None
ht = Hash_Table()
ht['apple'] = 2
ht['banana'] = 3
ht['coconut'] = 4
print(ht['banana'])
del ht['banana']
# print(ht['banana']) this will raise an error