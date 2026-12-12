from roboflow import Roboflow
rf = Roboflow(api_key="TUMHARI_API_KEY")
project = rf.workspace("university-project-w4b0s").project("pakistani-currency-note-data")
dataset = project.version(1).download("yolov8")