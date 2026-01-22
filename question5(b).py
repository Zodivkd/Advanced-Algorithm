"""
Multithreaded Sorting Application
==================================
Divides an array into two halves, sorts them in parallel using two threads,
then merges them using a third thread.
"""

import threading
import time

# Global arrays
original_array = [7, 12, 19, 3, 18, 4, 2, 6, 15, 8]
sorted_array = [0] * len(original_array)

# Subarrays for each sorting thread
subarray_0 = []
subarray_1 = []


def sorting_thread(thread_id, start_index, end_index):
    """
    Sorting thread function that sorts a portion of the array.
    
    Args:
        thread_id: ID of the thread (0 or 1)
        start_index: Starting index in the original array
        end_index: Ending index (exclusive) in the original array
    """
    global subarray_0, subarray_1
    
    # Extract the subarray
    subarray = original_array[start_index:end_index]
    
    print(f"Sorting Thread{thread_id} started")
    print(f"  Input: {subarray}")
    
    # Sort the subarray using merge sort
    subarray.sort()
    
    # Simulate some processing time
    time.sleep(0.5)
    
    # Store in appropriate global subarray
    if thread_id == 0:
        subarray_0 = subarray
    else:
        subarray_1 = subarray
    
    print(f"Sorting Thread{thread_id} completed")
    print(f"  Output: {subarray}")


def merge_thread():
    """
    Merging thread function that merges two sorted subarrays.
    """
    print("\nMerge Thread started")
    print(f"  Merging: {subarray_0} and {subarray_1}")
    
    # Merge the two sorted subarrays
    i = j = k = 0
    
    # Merge elements from both subarrays
    while i < len(subarray_0) and j < len(subarray_1):
        if subarray_0[i] <= subarray_1[j]:
            sorted_array[k] = subarray_0[i]
            i += 1
        else:
            sorted_array[k] = subarray_1[j]
            j += 1
        k += 1
    
    # Copy remaining elements from subarray_0, if any
    while i < len(subarray_0):
        sorted_array[k] = subarray_0[i]
        i += 1
        k += 1
    
    # Copy remaining elements from subarray_1, if any
    while j < len(subarray_1):
        sorted_array[k] = subarray_1[j]
        j += 1
        k += 1
    
    print("Merge Thread completed")
    print(f"  Result: {sorted_array}")


def main():
    """
    Main function that creates and manages all threads.
    """
    print("=" * 60)
    print("MULTITHREADED SORTING APPLICATION")
    print("=" * 60)
    print(f"\nOriginal List: {original_array}")
    print(f"Array Size: {len(original_array)}")
    
    # Calculate midpoint
    mid = len(original_array) // 2
    
    print(f"\nDividing array at index {mid}")
    print(f"  Left half:  indices 0 to {mid-1}")
    print(f"  Right half: indices {mid} to {len(original_array)-1}")
    print()
    
    # Create two sorting threads
    thread0 = threading.Thread(
        target=sorting_thread,
        args=(0, 0, mid),
        name="SortingThread0"
    )
    
    thread1 = threading.Thread(
        target=sorting_thread,
        args=(1, mid, len(original_array)),
        name="SortingThread1"
    )
    
    # Start sorting threads
    start_time = time.time()
    thread0.start()
    thread1.start()
    
    # Wait for both sorting threads to complete
    thread0.join()
    thread1.join()
    
    print("\n" + "-" * 60)
    print("Both sorting threads have completed")
    print("-" * 60)
    
    # Create and start merge thread
    merge_t = threading.Thread(
        target=merge_thread,
        name="MergeThread"
    )
    
    merge_t.start()
    merge_t.join()
    
    end_time = time.time()
    
    # Display final results
    print("\n" + "=" * 60)
    print("FINAL RESULTS")
    print("=" * 60)
    print(f"Original List: {original_array}")
    print(f"Sorted List:   {sorted_array}")
    print(f"\nTotal execution time: {end_time - start_time:.4f} seconds")
    print("=" * 60)
    
    # Verify correctness
    expected = sorted(original_array)
    if sorted_array == expected:
        print("✓ Sorting verified: CORRECT")
    else:
        print("✗ Sorting verified: INCORRECT")
        print(f"  Expected: {expected}")


if __name__ == "__main__":
    main()