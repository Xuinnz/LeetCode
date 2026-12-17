#include <stdint.h>
#include <stdbool.h>


typedef struct {
    // we use bitset, u64 to represent 64 numbers.
    // 15626 to represetn a million integers
    uint64_t bitset[15626];
} MyHashSet;


MyHashSet* myHashSetCreate() {
    return (MyHashSet*)calloc(1, sizeof(MyHashSet));
}

void myHashSetAdd(MyHashSet* obj, int key) {
    // key >> 6 to find the u64 slot
    // then find the bit slot, mask it, and perform or
    obj->bitset[key >> 6] |= (1ULL << (key & 63));
}

void myHashSetRemove(MyHashSet* obj, int key) {
    // to remove, use and to force the bitslot to 0
    obj->bitset[key >> 6] &= ~(1ULL << (key & 63));
}

bool myHashSetContains(MyHashSet* obj, int key) {
    return obj->bitset[key >> 6] & (1ULL << (key & 63));
}

void myHashSetFree(MyHashSet* obj) {
    free(obj);
}

/**
 * Your MyHashSet struct will be instantiated and called as such:
 * MyHashSet* obj = myHashSetCreate();
 * myHashSetAdd(obj, key);
 
 * myHashSetRemove(obj, key);
 
 * bool param_3 = myHashSetContains(obj, key);
 
 * myHashSetFree(obj);
*/
