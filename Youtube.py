from pymongo import MongoClient
from bson import ObjectId
client=MongoClient("mongodb+srv://youtubepy:youtubepy@project-cluster.4qu9xyy.mongodb.net/Youtube_Manager")
#not good idea to include id and pasword in code files
db=client["Youtube_Manager"]#it is database
vide0_collection=db["videos"]#it is collection
print(vide0_collection)

def list_videos():
    for video in vide0_collection.find():#videocollection.find()return iterable obje so we ll loop over there

        print(f"ID:{video['_id']},Name:{video['name']},time:{video['time']}")
def add_videos(name,time):
    vide0_collection.insert_one({"name":name,"time":time})
def update_video(video_id,name,time):
    vide0_collection.update_one(
        {'_id':ObjectId(video_id)},
        {"$set":{"name":name,"time":time}}
        )#1 parameter kisko 2#kise update krna
def delete_video(video_id):
    vide0_collection.delete_one({"_id":ObjectId(video_id)})


def main():
    while True:
        try:
            print("\n Youtube Manager with MongoDB")
            print("1.list all videos")
            print("2.Add video name ")
            print("3. Update videos")
            print("4. Delete videos")
            print("5. exit videos")
            choice=input("Enter your Choice: ")
            if choice=="1":
                list_videos()
            elif choice=="2":
                name=input("Enter the video name to be added : ")
                time=input("Enter the video time to be added : ")
                add_videos(name,time)
            elif choice=="3":
                video_id=input("enter the video_id to be updated : ")
                name=input("Enter the video name to be updated : ")
                time=input("enter the video time to be updated : ")
                update_video(video_id,name,time)
            elif choice=="4":
                video_id=input("Enter the video_id to be deleted : ")
                delete_video(video_id)
            elif choice=="5":
                break
            else:
                raise Exception("Error")
        except Exception as e:
            print(e)
if __name__=="__main__":
    main()