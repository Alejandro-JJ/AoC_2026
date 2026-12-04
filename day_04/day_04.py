import math

def cut(barcode, chunk_len):
    '''
    Aux function to properly cut in chunks 
    First, we pad with the difference between len and chunk size
    to avoid having a small short tail
    '''
    barcode_len = len(barcode)
    pad_len = math.ceil(barcode_len/chunk_len) * chunk_len - barcode_len 
    barcode_padded = barcode + '?'*pad_len
    chunks = [barcode_padded[x:x+chunk_len] for x in range(0,len(barcode_padded),chunk_len)]
    return chunks

def chunks_are_equal(chunks):
    '''
    Compares chunks
    Returns True if all are compatible
    ? are wildcards
    '''
    for i in range(len(chunks[0])):
        letters = [chunk[i] for chunk in chunks]
        letters = [l for l in letters if l!='?'] # clean, we ignore ?
        if len(letters)==0:
            continue # all wildcards
        if len(set(letters))!=1:
            return False
    return True


    

def crack(barcode):
    '''
    We can cut up the barcode into chunks of increasing length
    and compare those chunks. ? are wildcards
    The min length is the first length for which chunks dont contradict
    I guess...
    '''
    for chunk_len in range(1, len(barcode)):
        #print(f'Testing chunk_len {chunk_len}')
        chunks = cut(barcode, chunk_len)
        #print(f'Chunks: {chunks}')
        if chunks_are_equal(chunks):
            #print(f'Minimum len = {chunk_len}')
            return chunk_len
    return len(barcode)
        

with open('input.txt') as f:
    barcodes = [line.strip() for line in f.readlines()]

monster_barcode = ''.join(barcodes)

sol1 = 0
for barcode in barcodes:
    sol1 += crack(barcode)
print(f'Sol1: {sol1}')

sol2 = crack(monster_barcode)
print(f'Sol2: {sol2}')