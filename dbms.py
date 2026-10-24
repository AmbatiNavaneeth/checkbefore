diff between database and datawarehouse

https://www.geeksforgeeks.org/interview-experiences/database-interview-questions/

Process vs Thread
This is a very common OS interview question.
1. What is a process?
A process is a program that is currently executing.
Example: You open Chrome on your laptop. The operating system runs Chrome as one or more processes.
Other examples:
- Running a Python program.
- Opening VS Code.
- Running a Django server.

2. What is a thread?
A thread is the smallest unit of execution within a process.
A single process can have multiple threads working on different tasks.
Example: A browser can use different threads for handling user interactions, executing JavaScript, and performing other work.
Process: Web Browser

Own process resources and memory
Thread 1
User interaction
Thread 2
JavaScript
Thread 
Background work
Simplified illustration: actual browser architecture varies.

3. Process vs Thread: interview table
Feature	Process	Thread
Meaning	Executing program	Execution unit inside a process
Memory	Separate address space	Shares process memory with other threads
Creation	Generally more expensive	Generally less expensive
Communication	Usually requires IPC mechanisms	Can communicate through shared memory
Failure	Often isolated from other processes	A thread error can affect its entire process

Remember: Threads share the process's memory, but each thread has its own stack and execution state.
4. Real-time Python example
import threadingdef task():    print("Task is running")t1 = threading.Thread(target=task)t2 = threading.Thread(target=task)t1.start()t2.start()t1.join()t2.join()print("Main program finished")



Possible output:
Task is running
Task is running
Main program finished


The order of the first two lines is not guaranteed. Both threads execute the same function, and join() makes the main program wait for them to finish.
5. How to answer in an interview
Interviewer: What is the difference between a process and a thread?

Your answer:
"A process is a program in execution with its own address space and resources. A thread is a unit of execution within a process. Multiple threads in the same process share memory and resources, which makes communication easier, but it can also cause race conditions if shared data is not handled properly."

-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------
1. What is context switching?
Context switching is the process of saving the state of one running process or thread and loading the state of another so the CPU can switch execution.

Imagine you are studying Python, and suddenly you switch to solving SQL questions. Before switching, you need to remember where you stopped in Python so you can resume later.

The operating system does something similar when switching CPU execution between tasks.
2. How does it work?
Process A is running

CPU executes its instructions

Save Process A's context

Registers, program counter and other execution state

Load Process B's context

Restore the saved state of Process B

Process B is running

CPU continues its execution


The saved information is maintained in a structure such as the Process Control Block (PCB) for a process.
3. Why is context switching needed?
- Multitasking: Allows multiple programs to make progress.
- Time sharing: Gives different tasks turns to use the CPU.
- Interrupts: Lets the CPU respond to events that require attention.
- Waiting: Allows another task to run while one waits for I/O, such as disk or network operations.


----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------

What is CPU scheduling?
CPU scheduling is the process by which the operating system selects which process should execute on the CPU next.
Imagine three programs are ready to run, but your CPU core can execute only one thread at a time. The operating system uses a scheduling algorithm to decide which one gets the CPU.
The four algorithms you need to know are:
1. FCFS — First Come, First Served

The process that arrives first runs first. It is non-preemptive.

2. SJF — Shortest Job First
The process with the shortest CPU burst runs first. Basic SJF is non-preemptive.

3. Priority Scheduling
The process with the highest priority runs first. It can be preemptive or non-preemptive.

4. Round Robin (RR)
Each process gets a fixed time slice called a time quantum. It is preemptive.

----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------
























