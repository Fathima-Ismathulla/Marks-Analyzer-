
import statistics
import matplotlib.pyplot as plt


# FUNCTION 1: COLLECT MARKS

def collect_marks():

    # Part 1: Data Collection

    marks = [ ]

    print("==============================")
    print("STUDENT MARKS ANALYZER")
    print("==============================")

    for i in range(10):
        while True:
            try:
                score = float(input(f"Enter marks for student {i + 1}: "))

                if 0 <= score <= 100:
                    marks.append(score)
                    break
                else:
                    print("Please enter marks between 0 and 100.")

            except ValueError:
                print("Invalid input. Please enter a number.")

    return marks


# FUNCTION 2: CALCULATE MEAN

def calculate_mean(marks):

    return statistics.mean(marks)


# FUNCTION 3: CALCULATE MEDIAN

def calculate_median(marks):

    return statistics.median(marks)


# FUNCTION 4: CALCULATE VARIANCE

def calculate_variance(marks):

    return statistics.pvariance(marks)


# FUNCTION 5: CALCULATE PROBABILITY ANALYSIS

def calculate_probability(marks):

    total = len(marks)

    # Assume 50 marks is the pass mark

    # Probability of selecting a student who passed
    passed = sum(score >= 50 for score in marks)

    # Probability of selecting a student who failed
    failed = sum(score < 50 for score in marks)

    # Probability of selecting a student who scored above 80
    above_80 = sum(score > 80 for score in marks)

    prob_pass = passed / total
    prob_above_80 = above_80 / total
    prob_fail = failed / total

    pass_percentage = prob_pass * 100
    fail_percentage = prob_fail * 100

    return (
        prob_pass,
        prob_above_80,
        prob_fail,
        pass_percentage,
        fail_percentage
    )


# FUNCTION 6: DISPLAY MARKS

def display_marks(marks):

    print("\n======== STUDENT MARKS ========")

    for i, score in enumerate(marks, start=1):
        print(f"Student {i}: {score}")


# FUNCTION 7: DISPLAY STATISTICS

def display_statistics(marks):

    mean = calculate_mean(marks)

    median = calculate_median(marks)

    variance = calculate_variance(marks)

    maximum = max(marks)

    minimum = min(marks)

    (
        prob_pass,
        prob_above_80,
        prob_fail,
        pass_percentage,
        fail_percentage
    ) = calculate_probability(marks)

    # ANALYSIS RESULT

    print("\n====== STATISTICAL ANALYSIS ======")

    print("Student Marks:", marks)

    print(f"Mean: {mean:.2f}")
    print(f"Median: {median:.2f}")
    print(f"Maximum Score: {maximum:.2f}")
    print(f"Minimum Score: {minimum:.2f}")
    print(f"Variance: {variance:.2f}")

    print(f"Pass Percentage: {pass_percentage:.2f}%")
    print(f"Fail Percentage: {fail_percentage:.2f}%")

    # DISPLAY PROBABILITY RESULTS

    print("\n======= PROBABILITY ANALYSIS =======")

    print(f"Probability of Passing: {prob_pass:.2f}")
    print(f"Probability of Scoring Above 80: {prob_above_80:.2f}")
    print(f"Probability of Failing: {prob_fail:.2f}")


# FUNCTION 8: GENERATE GRAPHS

def generate_graphs(marks):

    students = list(range(1, len(marks) + 1))

    plt.figure(figsize=(12, 9))

    # 1. BAR CHART

    plt.subplot(2, 2, 1)

    plt.bar(students, marks)

    plt.title("Student vs Marks - Bar Chart")
    plt.xlabel("Student Number")
    plt.ylabel("Marks")
    plt.xticks(students)

    # 2. LINE CHART

    plt.subplot(2, 2, 2)

    plt.plot(students, marks, marker="o")

    plt.title("Marks Trend - Line Chart")
    plt.xlabel("Student Number")
    plt.ylabel("Marks")
    plt.xticks(students)

    # 3. HISTOGRAM

    plt.subplot(2, 2, 3)

    plt.hist(marks, bins=5, edgecolor="black")

    plt.title("Score Distribution - Histogram")
    plt.xlabel("Marks")
    plt.ylabel("Number of Students")

    # 4. SCATTER PLOT

    plt.subplot(2, 2, 4)

    plt.scatter(students, marks)

    plt.title("Student vs Marks - Scatter Plot")
    plt.xlabel("Student Number")
    plt.ylabel("Marks")
    plt.xticks(students)
    plt.grid(True)
    
    plt.tight_layout()
    plt.show()


# FUNCTION 9: MAIN FUNCTION

def main():

    # Collect student marks

    marks = collect_marks()

    # Display marks

    display_marks(marks)

    # Display statistical and probability results

    display_statistics(marks)

    # Generate all four graphs

    generate_graphs(marks)


# START THE PROGRAM

if __name__ == "__main__":

    main()

