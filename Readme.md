YouTube Manager using MongoDB (CLI Project)

This is a simple command-line based YouTube Manager project built using Python and MongoDB Atlas.
The project helps in understanding how to connect a Python application with MongoDB and perform basic database operations.

This project was created mainly for learning backend concepts, MongoDB structure, and CRUD operations.

What this project does

Using this application, a user can:

Add a video (name and duration)

View all stored videos

Update a video using its MongoDB ID

Delete a video using its MongoDB ID

All data is stored in MongoDB Atlas (cloud database).

Technologies Used

Python

MongoDB Atlas

PyMongo

BSON (ObjectId)

How data is stored

Each video is stored as a MongoDB document inside the videos collection.

Example structure:

{
  "_id": ObjectId("65f2a7c91a2b4c9f9d7e1234"),
  "name": "Python Tutorial",
  "time": "10 min"
}


MongoDB automatically generates the _id field using BSON ObjectId.

Project Flow (Simple Explanation)

User interacts with the program using the terminal

Python code handles the logic

PyMongo connects Python with MongoDB Atlas

Data is stored or updated in the database

Flow:

User → Python CLI → MongoDB Atlas

How to Run the Project

Make sure Python is installed

Install required library:

pip install pymongo


Update the MongoDB connection string in the code

Run the file:

python main.py


You will see a menu like:

Youtube Manager with MongoDB
1. List all videos
2. Add video
3. Update video
4. Delete video
5. Exit

Important Notes

MongoDB _id is not a string, it is of type ObjectId

While updating or deleting a video, the entered ID is converted into ObjectId

MongoDB Atlas is used instead of a local database

For public repositories, database credentials should not be hard-coded (environment variables are recommended)

Learning Outcomes

From this project, I learned:

How MongoDB Atlas works

Difference between Database, Collection, and Document

What BSON and ObjectId are

How to perform CRUD operations using PyMongo

How backend logic interacts with a database

Possible Improvements

Use .env file for database credentials

Add input validation

Handle invalid ObjectId errors properly

Convert this CLI app into a REST API using Flask or FastAPI

Author

Rajnish
Student | Learning Python & Backend Development