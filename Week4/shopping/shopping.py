import csv
import sys

from sklearn.model_selection import train_test_split
from sklearn.neighbors import KNeighborsClassifier

TEST_SIZE = 0.4


def main():

    # Check command-line arguments
    if len(sys.argv) != 2:
        sys.exit("Usage: python shopping.py data")

    # Load data from spreadsheet and split into train and test sets
    evidence, labels = load_data(sys.argv[1])
    X_train, X_test, y_train, y_test = train_test_split(
        evidence, labels, test_size=TEST_SIZE
    )

    # Train model and make predictions
    model = train_model(X_train, y_train)
    predictions = model.predict(X_test)
    sensitivity, specificity = evaluate(y_test, predictions)

    # Print results
    print(f"Correct: {(y_test == predictions).sum()}")
    print(f"Incorrect: {(y_test != predictions).sum()}")
    print(f"True Positive Rate: {100 * sensitivity:.2f}%")
    print(f"True Negative Rate: {100 * specificity:.2f}%")


def load_data(filename):
    # Numerical values for months
    monthsNums = {'Jan': 0, 'Feb': 1, 'Mar': 2, 'Apr': 3, 'May': 4, 'June': 5, 'Jul': 6, 'Aug': 7, 'Sep': 8, 'Oct': 9, 'Nov': 10, 'Dec': 11}

    # Numberical values for visitor types
    visitorTypeNums = {'Returning_Visitor': 1, 'New_Visitor': 0, 'Other': 0}

    # Numerical values for TRUE and FALSE strings
    boolNums = {'TRUE': 1, 'FALSE': 0}

    # Lists for evidence and labels

    evidence = []
    labels = []

    with open(filename, newline="") as f:
        content = csv.DictReader(f, delimiter=",")

        # Iterate through the rows of the file
        for row in content:
            info = []
            
            # Check what the header is and append accordingly
            for column in row:
                if column == "Month":
                    info.append(monthsNums[row[column]])
                elif column == "VisitorType":
                    info.append(visitorTypeNums[row[column]])
                elif column == "Weekend":
                    info.append(boolNums[row[column]])
                elif column == "Revenue":
                    labels.append(boolNums[row[column]])
                else:
                    info.append(float(row[column]))
            
            evidence.append(info)
    
    return (evidence, labels)


def train_model(evidence, labels):
    # Defining the model
    model = KNeighborsClassifier(n_neighbors=1)

    # Fit the model to the data
    model.fit(evidence, labels)

    return model


def evaluate(labels, predictions):
    # Defining arrays that contain the number of correct and incorrect predictions for sensitivity and specificity respectively

    sensCalc = [0, 0]
    specCalc = [0, 0]

    for i in range(len(predictions)):
        # Handle case where it was actually true (sensitivity)
        if labels[i] == 1:
            if predictions[i] == 1:
                sensCalc[0] += 1
            else:
                sensCalc[1] += 1
        
        # Handle case where it was actually false (specificity)
        else:
            if predictions[i] == 0:
                specCalc[0] += 1
            else:
                specCalc[1] += 1
    
    # Return sensitivity and specificity respectively
    return (sensCalc[0] / (sensCalc[0] + sensCalc[1])), (specCalc[0] / (specCalc[0] + specCalc[1]))


if __name__ == "__main__":
    main()
