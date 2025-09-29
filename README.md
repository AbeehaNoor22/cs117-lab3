# cs117-lab3
This repository includes a python calculator and 2 assembly calculators
1. Assembly Reflections
Q: What did you notice about registers and instructions?
Ans: Registers are small storage locations used to hold data temporarily for operations. They are located inside CPU.
Instructions are low-level commands. They control CPU to execute tasks like data movement, arithmetic and logic.
Q: How is coding in Assembly different from Python?
Ans: Assembly is low level and hardware specific. It requires manual control of memory and registers.
Python is high level and handle most operations automatically.
2. Python Reflections
Q: Why is Python easier/faster for building the same project?
Ans: Python is easier and faster for the user because it a high-level language that makes coding more easier and less time-consuming for the developer, it has huge libraries that enables the coder to use simple word instead of explaining each word of code also it has automated memory management system.
Q: Which features of Python help abstraction (variables, functions, loops)?
Ans: The python interpreter and its runtime system has enables the coders to use abstraction in variables (not having to define the registers, length data type etc), functions (using small keywords for functions and not having to explain each step) and loops (the repition of a function till the user exits it).

| Feature             | Assembly Example | Python Example | Notes |
|---------------------|------------------|----------------|----------|
| Variable storage    | register, eax    | numb1 = 4      | python storage is object based, asm storage is address based |
| Printing Output     | x86, Linux NASM  | print ()       | py prints directly using built-in abstract function, asm requires mannual printing    |       
| Arithmetic          | add ax, bx       | x + y          | py uses pre-defined functions while asm requires explicit register loading     |
