def analyse_sequence(sequence):
    length=len(sequence)
    print(sequence,",","Length:",length)

    print("A:",sequence.count("A"))
    print("G:",sequence.count("G"))
    print("T:",sequence.count("T"))
    print("C:",sequence.count("C"))

    gc_content=(sequence.count("G")+sequence.count("C"))/length * 100
    print(f"GC Content:{gc_content:.2f}%")


    return gc_content
        

sequences={}
current_id=""
with open("sequence.fasta") as file:
    for line in file:
        line=line.strip()

        if line.startswith(">"):
            current_id=line[1:]
            sequences[current_id]=""
        else:
            sequences[current_id]+=line
            
print("Total sequences:",len(sequences))

valid_sequences=0
total_gc=0
longest=""

for current_id, sequence in sequences.items():
  
    print("-" * 40)
    print(f"\n{current_id}")

    valid=True

    for letter in sequence:
        if letter not in "AGTC":
            valid=False
            break

    if not valid:
        print("Invalid:", current_id)
        continue

    valid_sequences+=1

    gc_content=analyse_sequence(sequence)

    total_gc+=gc_content

    if len(sequence) > len(longest):
        longest=sequence



average_gc = total_gc / valid_sequences
print("-" * 40)
print(f"Average GC%:{average_gc:.2f}%")
print("-" * 40)
print("Longest Sequence:",longest)
print("-" * 40)
    
