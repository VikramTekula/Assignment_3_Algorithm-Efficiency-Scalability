import random
import time
import matplotlib.pyplot as plt


# ============================================================
# Randomized Quicksort
# ============================================================

def randomized_partition(arr, low, high):

    pivot_index = random.randint(low, high)

    arr[pivot_index], arr[high] = arr[high], arr[pivot_index]

    pivot = arr[high]

    i = low - 1

    for j in range(low, high):

        if arr[j] <= pivot:

            i += 1

            arr[i], arr[j] = arr[j], arr[i]


    arr[i + 1], arr[high] = arr[high], arr[i + 1]

    return i + 1



def randomized_quicksort(arr, low=0, high=None):

    if high is None:
        high = len(arr)-1


    if low < high:

        pivot = randomized_partition(
            arr,
            low,
            high
        )

        randomized_quicksort(
            arr,
            low,
            pivot-1
        )

        randomized_quicksort(
            arr,
            pivot+1,
            high
        )

    return arr



# ============================================================
# Deterministic Quicksort
# First element as pivot
# ============================================================

def deterministic_partition(arr, low, high):

    pivot = arr[low]

    i = low + 1

    j = high


    while True:

        while i <= j and arr[i] <= pivot:
            i += 1

        while i <= j and arr[j] >= pivot:
            j -= 1


        if i <= j:

            arr[i], arr[j] = arr[j], arr[i]

        else:
            break


    arr[low], arr[j] = arr[j], arr[low]

    return j



def deterministic_quicksort(arr, low=0, high=None):

    if high is None:
        high = len(arr)-1


    if low < high:

        pivot = deterministic_partition(
            arr,
            low,
            high
        )

        deterministic_quicksort(
            arr,
            low,
            pivot-1
        )

        deterministic_quicksort(
            arr,
            pivot+1,
            high
        )

    return arr



# ============================================================
# Runtime Measurement
# ============================================================

def measure_time(function, data):

    start = time.perf_counter()

    function(data.copy())

    end = time.perf_counter()

    return end-start



# ============================================================
# Generate Test Data
# ============================================================

def generate_data(size):

    return {

        "Random":
            [
                random.randint(1,100000)
                for _ in range(size)
            ],


        "Sorted":
            list(range(size)),


        "Reverse":
            list(range(size,0,-1)),


        "Repeated":
            [
                random.randint(1,20)
                for _ in range(size)
            ]

    }



# ============================================================
# Benchmark
# ============================================================

sizes = [
    500,
    600,
    700,
    800,
    900
]


results_randomized = {}
results_deterministic = {}


for name in [
    "Random",
    "Sorted",
    "Reverse",
    "Repeated"
]:

    results_randomized[name] = []
    results_deterministic[name] = []


for size in sizes:


    datasets = generate_data(size)


    for name,data in datasets.items():


        r_time = measure_time(
            randomized_quicksort,
            data
        )


        d_time = measure_time(
            deterministic_quicksort,
            data
        )


        results_randomized[name].append(r_time)

        results_deterministic[name].append(d_time)



# ============================================================
# Plot Results
# ============================================================


for dataset in results_randomized:

    plt.figure(figsize=(8,5))


    plt.plot(
        sizes,
        results_randomized[dataset],
        marker="o",
        label="Randomized Quicksort"
    )


    plt.plot(
        sizes,
        results_deterministic[dataset],
        marker="s",
        label="Deterministic Quicksort"
    )


    plt.title(
        f"QuickSort Performance - {dataset} Data"
    )


    plt.xlabel(
        "Input Size"
    )


    plt.ylabel(
        "Execution Time(seconds)"
    )


    plt.legend()

    plt.grid()

    plt.show()
