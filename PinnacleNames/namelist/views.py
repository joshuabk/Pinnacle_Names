from django.shortcuts import render

from django.shortcuts import render

# Create your views here.
from django.shortcuts import render, redirect

import pydicom as pyd
import os
#import pymedphys
import tarfile
from pathlib import Path
import shutil
from io import TextIOWrapper
import csv

#from pymedphys.experimental.pinnacle import PinnacleExport

# Create your views here.


def Import(request):
    print(request.method)
    if request.method  == 'POST':
        #form = SaveFileForm(request.POST, request.FILES)
        print("attempting to upload")
        tarFileFolder = request.FILES.getlist('tarFileFolder')
        pathOut = 'C:\\Pinnacle'
        #empty_parentFolder(pathOut)
        totalNamesList = []
        print("file uploaded")
        csvList = []
        for tar in tarFileFolder:

            #empty_parentFolder(pathOut)
            #print(tarFile)
            print('it has been submitted')
            #PtName = str(plan.PatientName)
            

            destination  =  'C:\\NamesOut'
            #extractFiles(tar, pathOut)
            totalNamesList, csvList = extractPatientFiles(tar, pathOut, totalNamesList, csvList)
            #exportPatients(pathOut, destination)
            #nameList = exportPatientNames(pathOut, destination, tar)
            nameList = []
            #for name in nameList:
        save_names_csv(
        csvList,
        r"C:\\Pinnacle\\patients.csv"
        )

                #totalNamesList.append(name)
        return render(request, 'Result.html', {"Names":  totalNamesList})
    else:
        print("this worked")
        return render(request, 'Import.html', {})

def extractPatientFiles(tar_file, dest, nameList,csvList, encoding="utf-8"):
    
    destination_directory = dest

    tar_file_path = 'C:\\Users\\joshu\\Pinnacle\\01202020.2'
    # Open the tar file


    def sanitize_filename(filename):
        invalid_chars = '<>:"|?*'
        for char in invalid_chars:
            filename = filename.replace(char, ".")
        return filename

    with tarfile.open(fileobj=tar_file, mode="r:*") as tar:
           csvList =[]
           for member in tar:
                if not member.isfile():
                    continue
                if Path(member.name).name == "Patient":
        
                
                    f = tar.extractfile(member)
                    text_file = TextIOWrapper(f, encoding="utf-8", errors="replace")
                    
                    for line in text_file:
                                #line = line.rstrip("\n")
                                
                                if line.lstrip().startswith("LastName"):
                                    Last = line.rstrip()[12:-2]
                                    print(line.rstrip()[12:])
                                    print(line)
                                elif line.lstrip().startswith("FirstName"):
                                    First = line.rstrip()[13:-2]
                                    print(line.rstrip()[13:])
                                elif line.lstrip().startswith("PatientID"):
                                    ID = line.rstrip()[15:-1]
                                    print(line.rstrip()[15:-1])
                                elif line.lstrip().startswith("DateOfBirth"):
                                    DOB = line.rstrip()[15:-2]
                                    print(line.rstrip()[15:-2])
                    nameList.append(Last+",  "+First+",       ID:"+ID+",       DOB: "+ DOB+",       File: "+tar_file.name)
                    csvList.append([Last, First, ID, DOB, tar_file.name])
   
    #return data.decode(encoding, errors="replace")
    
    return nameList, csvList

    print('complete')


def extractFiles(tar_file, dest):
    
    destination_directory = dest

    tar_file_path = 'C:\\Users\\joshu\\Pinnacle\\01202020.2'
    # Open the tar file


    def sanitize_filename(filename):
        invalid_chars = '<>:"|?*'
        for char in invalid_chars:
            filename = filename.replace(char, ".")
        return filename

    with tarfile.open(fileobj=tar_file, mode ='r') as tar:
        # Extract all the contents into the directory specified by extract_path
        for member in tar.getmembers():
            member.name = sanitize_filename(member.name)
            #print(member.name)
            
            tar.extract(member, path=destination_directory)
            

    print('complete')



def exportPatientNames(parent_dir, export_dir, tarFile):

        parent_directory = 'C:\\Pinnacle'
        export_dir = 'C:\\Users\\joshu\\Pinnacle\\PatientPlans'
        folder1 = ''
        for file in os.listdir(parent_directory):
            print(file)
            if file[:12] == 'Institution_':
                print(file)
                folder1 = file


        folder2 =  os.listdir(os.path.join(parent_directory, folder1))[0]
        parentPath = Path(os.path.join(parent_dir, folder1, folder2))
        nameList = []
        for dir in parentPath.iterdir():
            print("interating")
            path2 = Path(dir)
            for file2 in path2.iterdir():
                #print(file2.name)
                if file2.name == "Patient":
                    print("patient file")
                    with open(file2, "r", encoding="utf-8", errors="replace") as f:
                        
                        for line in f:
                            if line.lstrip().startswith("LastName"):
                                Last = line.rstrip()[12:-2]
                                print(line.rstrip()[12:])
                            elif line.lstrip().startswith("FirstName"):
                                First = line.rstrip()[13:-2]
                                print(line.rstrip()[13:])
                            elif line.lstrip().startswith("PatientID"):
                                ID = line.rstrip()[15:-1]
                                print(line.rstrip()[15:-1])
                            elif line.lstrip().startswith("DateOfBirth"):
                                DOB = line.rstrip()[15:-2]
                                print(line.rstrip()[15:-2])
                        nameList.append(Last+",  "+First+",      ID:"+ID+",      DOB: "+ DOB+",      File: "+tarFile.name)
                       
def empty_parentFolder(folder_path):
        for item in os.listdir(folder_path):
            item_path = os.path.join(folder_path, item)
            if os.path.isfile(item_path):
                os.remove(item_path)  # Delete the file.
            elif os.path.isdir(item_path):
                shutil.rmtree(item_path)  # Delete the directory and all its contents.
        print('list empty print')
        for item in os.listdir(folder_path):
            print(item)

def find_tar_files(root_dir: str | Path) -> list[Path]:
    root = Path(root_dir)
    # ** recursive search, * any name
    tar_files = list(root.rglob("*.tar*"))  # catches .tar, .tar.gz, .tar.bz2, .tgz
    
    # More precise version (recommended):
    '''tar_files = [
        p for p in root.rglob("*")
        if p.is_file() and p.suffix in {".tar", ".gz", ".bz2", ".xz", ".tgz"}
        and (p.suffix == ".tar" or p.stem.endswith(".tar"))
    ]'''
    
    return tar_files
import csv
from pathlib import Path

def save_names_csv(nameList, output_path):
    output_path = Path(output_path)

    with output_path.open("w", newline="", encoding="utf-8") as f:
        writer = csv.writer(f)
        writer.writerow(["First", "Last", "ID", "DOB", "File"])  # single column header

        for name in nameList:
            writer.writerow([name[0], name[1], name[2], name[3], name[4]])

# Example usage
