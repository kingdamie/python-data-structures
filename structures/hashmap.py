# Hashmap: find a value by its key (Python's dict is a hashmap)
# set, get, delete: O(1) on average
#
# How it works: hash(key) turns the key into a number,
# and that number picks which "bucket" (small list) the pair goes into.


# without a hashmap: a list of (name, phone) pairs we have to search
class NaivePhoneBook:
    def __init__(self):
        self.contacts = []

    def add(self, name, phone):
        self.contacts.append((name, phone))

    # O(n): check every contact
    def get(self, name):
        for contact in self.contacts:
            if contact[0] == name:
                return contact[1]
        return None


# with a hashmap
class HashMap:
    def __init__(self, size=10):
        self.size = size
        self.buckets = []
        for i in range(size):
            self.buckets.append([])

    def get_bucket(self, key):
        index = hash(key) % self.size
        return self.buckets[index]

    # O(1) on average
    def set(self, key, value):
        bucket = self.get_bucket(key)
        for pair in bucket:
            if pair[0] == key:
                pair[1] = value  # key already exists, update it
                return
        bucket.append([key, value])

    # O(1) on average
    def get(self, key):
        bucket = self.get_bucket(key)
        for pair in bucket:
            if pair[0] == key:
                return pair[1]
        return None

    # O(1) on average
    def delete(self, key):
        bucket = self.get_bucket(key)
        for pair in bucket:
            if pair[0] == key:
                bucket.remove(pair)
                return True
        return False

    def keys(self):
        result = []
        for bucket in self.buckets:
            for pair in bucket:
                result.append(pair[0])
        return result


def demo():
    print("--- Without hashmap ---")
    naive = NaivePhoneBook()
    naive.add("Tunde", "0801 000 0001")
    naive.add("Amaka", "0802 000 0002")
    print("Amaka:", naive.get("Amaka"), "(searched the list)")

    print("\n--- With hashmap ---")
    phone_book = HashMap()
    phone_book.set("Tunde", "0801 000 0001")
    phone_book.set("Amaka", "0802 000 0002")
    phone_book.set("Musa", "0803 000 0003")
    print("Amaka:", phone_book.get("Amaka"), "(went straight to her bucket)")

    phone_book.set("Amaka", "0809 999 9999")
    print("Amaka after update:", phone_book.get("Amaka"))

    phone_book.delete("Musa")
    print("Contacts:", phone_book.keys())


if __name__ == "__main__":
    demo()
