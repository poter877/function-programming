def list_files(parent_directory, current_filepath=""):
    a = [] 
    for i in parent_directory:
        current_path = current_filepath + "/" + i 
        if parent_directory[i] ==None:
            a.append(current_path)
        else:
            a.extend(list_files(parent_directory[i], current_filepath=current_path))
    return a 
