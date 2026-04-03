import shutil
import datetime

with open('README.txt', 'w') as f:
    f.write("A-Grade Inventory Management API Endpoints\n")
    f.write("------------------------------------------\n")
    f.write("/getSingleProduct?id=<val>   -> Retreive JSON product record\n")
    f.write("/getAll                      -> Retrieve all database inventory\n")
    f.write("/addNew                      -> POST JSON product to add new inventory\n")
    f.write("/deleteOne?id=<val>          -> Deletes targeted product by integer\n")
    f.write("/startsWith?letter=<val>     -> Fetches all matching name prefixes\n")
    f.write("/paginate?start=<x>&end=<y>  -> Queries limits batch arrays\n")
    f.write("/convert?id=<val>            -> Validates live currency exchange conversion\n")
    f.write("/metrics                     -> Prometheus Live API Monitoring Dashboard\n")

date_str = datetime.datetime.now().strftime("%Y-%m-%d-%H%M")
filename = f"complete-{date_str}"
shutil.make_archive(filename, 'zip', '.')