def to_bytecode() -> list[str]:
  with open('input.sfpl', 'rt') as file:
    code = file.read().split('\n')
  
  output_bytecodes = []
  variables = {}
  ntv = {}
  v_count = 1
  for i in code:
    if i == '': continue
    if i.startswith('//'): continue
    output_bytecode = ""
    i = i.split()
    for idx, j in enumerate(i):
      if j.startswith('\'') and j.endswith('\''):
        i[idx] = ord(j[1])
    if i[0] == 'decl':
      variables[v_count+0x7e] = [i[1], 0]
      ntv[i[1]] = v_count
      v_count += 1
    if i[0] == 'set' and i[2] == '<-':
      variables[ntv[i[1]]+0x7e][1] = int(i[3])
      output_bytecode = f'SET {hex(ntv[i[1]]+0x7e)} {i[3]}'
    if i[0] == 'addv' and i[2] == '<-':
      variables[ntv[i[1]]+0x7e][1] = variables[ntv[i[3]]+0x7e][1] + variables[ntv[i[4]]+0x7e][1]
      output_bytecode = f'ADD {hex(ntv[i[1]]+0x7e)} {variables[ntv[i[3]]+0x7e][1]} {variables[ntv[i[4]]+0x7e][1]}'
    if i[0] == 'printintv':
      output_bytecode = f'PRINTINTV {hex(ntv[i[1]]+0x7e)}'
    if i[0] == 'printv':
      output_bytecode = f'PRINTV {hex(ntv[i[1]]+0x7e)} {i[2]}'
      
    output_bytecodes.append(output_bytecode) if output_bytecode else ...
  return output_bytecodes

# 0x7f=0xff is variable memory
def to_assembly() -> list[str]:
  with open('output.sfplbc', 'rt') as file:
    code = file.read().split('\n')
  
  output_asm = []
  for i in code:
    if i == '':
      continue
    i = i.split()
    if i[0] == 'SET':
      output_asm.append(f'ldi r0 {i[2]}')
      output_asm.append(f'str {i[1]} r0')
    if i[0] == 'ADD':
      output_asm.append(f'ldi r0 {i[2]}')
      output_asm.append(f'ldi r1 {i[3]}')
      output_asm.append('add r2 r0 r1')
      output_asm.append(f'str {i[1]} r2')
    if i[0] == 'PRINTINTV':
      output_asm.append(f'ld {i[1]} r6')
      output_asm.append(f'ldi r1 48')
      output_asm.append(f'add r6 r6 r1')
      output_asm.append(f'ldi r0 128')
      output_asm.append(f'ldi r7 {i[2]}')
      output_asm.append(f'add r6 r6 r0')
      output_asm.append(f'sub r6 r6 r0')
    if i[0] == 'PRINTV':
      output_asm.append(f'ld {i[1]} r6')
      output_asm.append(f'ldi r0 128')
      output_asm.append(f'ldi r7 {i[2]}')
      output_asm.append(f'add r6 r6 r0')
      output_asm.append(f'sub r6 r6 r0')
  output_asm.append('hlt')
  return output_asm

if __name__ == "__main__":
  with open('output.sfplbc', 'wt') as output:
    for v in to_bytecode():
      output.write(v + '\n')

  with open('output.s', 'wt') as output:
    for v in to_assembly():
      output.write('\n' + v)
  
  print("Bytecode output in output.sfplbc\nAssembly output in output.s")