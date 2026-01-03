#Works for Associative Functions Only 

class SegmentTree:
    def combine(self, a, b):
        # placeholder combine method - edit this in-class
        return a + b

    def __init__(self, data):
        self.n = len(data)
        self.func = self.combine 
        self.IDENTITY = 0  # Identity element for sum operation
        self.tree = [self.IDENTITY] * (2 * self.n)
        self.build(data)

    def build(self, data):
        for i in range(self.n):
            self.tree[self.n + i] = data[i]
        for i in range(self.n - 1, 0, -1):
            self.tree[i] = self.func(self.tree[i * 2], self.tree[i * 2 + 1])

    def update(self, index, value):
        index += self.n
        self.tree[index] = value
        while index > 1:
            index //= 2
            self.tree[index] = self.func(self.tree[index * 2], self.tree[index * 2 + 1])

    def query(self, left, right):
        # Query in exclusive range [left, right)
        res = self.IDENTITY
        left += self.n
        right += self.n 
        while left < right:
            if left & 1:
                res = self.func(res, self.tree[left])
                left += 1
            if right & 1:
                right -= 1
                res = self.func(res, self.tree[right])
            left //= 2
            right //= 2

        return res
