class CountedObject:
    total_created = 0
    total_alive = 0

    def __init__(self):
        CountedObject.total_created += 1
        CountedObject.total_alive += 1
        self.number_serial = CountedObject.total_created

    def __del__(self):
        CountedObject.total_alive -= 1

    @classmethod
    def allocated_num(cls):
        return cls.total_alive

obj1 = CountedObject()
obj2 = CountedObject()
print("Total alive:", CountedObject.allocated_num()) 

del obj1
print("Total alive after deleting obj1:", CountedObject.allocated_num()) 
