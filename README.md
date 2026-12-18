

1.  Clone the repo to your IDE
2.  Create the .Venv (the virtual environment) either with the GUI or with this command: python -m venv venv
3.  Start the virtual enviroment by running this command: "**.venv\Scripts\Activate.ps1" or click on the Activate.ps1 file in your IDE and run it
4.  install the dependencies with this command: python -m pip install -e.
6. run the program with "Python ProgramSelector.py -h" for help with what launch options and how to run the program


if you intend to run the image gesture evaluation or machine learning option. you need to go to https://www.kaggle.com/datasets/maltesludvigsen/med3-group1-dsl-dataset and acquire the datasets. These should be unpacked somewhere on your pc, and their path name should not have any non standard characters or spaces in it.

the program can be run with -LC for live comparison, -ML "insert path here" for creating a csv dataset from filepath with alphabet. -IGE "insert file path" for running image gesture evaluation on images at the file path.




For testing the machine learning system, you must follow step 1 to 4 and then switch to the machine learning branch and follow these steps:

1.  For testing the machine learning with your own dataset, go to src/ML/modelRun.py
2.  on line 10, you can change the path from the provided CSV dataset to your own CSV dataset.
3.  now you can press go/play in your IDE to start the test.
