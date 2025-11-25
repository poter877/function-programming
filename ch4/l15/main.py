def count_nested_levels(nested_documents, target_document_id, level=1):
    l = -1 
    for i in nested_documents :
        if target_document_id == i :
            return level
        else:
            l= count_nested_levels(nested_documents[i],target_document_id,level+1)
            if l > -1 :
                return l 
    return l  
