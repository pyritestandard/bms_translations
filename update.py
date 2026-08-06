source_iso_code='en'
file_extension='.lang'
iso_codes=[] 

def parse_file(file): # Creates a dictionary with the variables already present in the .lang file
    lines=file.readlines()
    result={}
    for l in lines:
        ls=l.strip(' ')
        if not ls.startswith('#') and not ls=='\n':
            ind=ls.find('=')
            result.update({ls[:ind]:ls[ind+1:]})
    return result

def rewrite_lines(file,old_vars): # Rewrites every line containing an existing variable in the dictionary to match its value 
    result=file.readlines()
    for i,l in enumerate(result):
        ls=l.strip(' ')
        i1=ls.find('=')
        name=ls[:i1]
        if ls.startswith('#') or ls=='\n':
            continue
        if not old_vars.get(name)==None:
            i2=l.find('=')
            result[i]=l[:i2]+'='+old_vars.get(name)
    return result

def update_lang(iso_codes):
    source_path=source_iso_code+file_extension
    for code in iso_codes:

        path=code+file_extension
        new_path='new_'+path

        file=open(path,'r',encoding='utf-8')
        old_vars=parse_file(file)
        file.close()

        file=open(source_path,'r',encoding='utf-8')
        new_lines=rewrite_lines(file,old_vars)
        file.close()

        file=open(new_path,'x',encoding='utf-8')
        for l in new_lines:
            file.write(l)
     
while True:
    print('Please input an ISO language code to update, type "start" to begin, or type "exit" to cancel.\n')
    temp=input()
    if temp=='exit':
        exit()
    if temp=='start' and len(iso_codes)>0:
        break
    iso_codes.append(temp)
update_lang(iso_codes)