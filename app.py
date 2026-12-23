class MinHeap:
    def __init__(self):self.items=[]
    def push(self,value):
        self.items.append(value);i=len(self.items)-1
        while i:
            parent=(i-1)//2
            if self.items[parent]<=self.items[i]:break
            self.items[parent],self.items[i]=self.items[i],self.items[parent];i=parent
    def pop(self):
        if not self.items:raise IndexError("empty heap")
        smallest=self.items[0];last=self.items.pop()
        if self.items:
            self.items[0]=last;i=0
            while True:
                left=2*i+1;right=left+1;candidate=i
                for child in (left,right):
                    if child<len(self.items) and self.items[child]<self.items[candidate]:candidate=child
                if candidate==i:break
                self.items[i],self.items[candidate]=self.items[candidate],self.items[i];i=candidate
        return smallest
