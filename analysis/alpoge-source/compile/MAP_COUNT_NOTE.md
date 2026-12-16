# Linux `vm.max_map_count` and Lean imports

The aggregator module `P.M95433` (project-11) imports almost the whole project
(2,393 modules) on top of Mathlib. Lean (module system) maps each `.olean`,
`.olean.private` and `.olean.server` file separately. Mathlib alone has about
52,000 such files, so a process importing the whole abc closure needs more than
the default 65,530 memory mappings. Symptom: `INTERNAL PANIC: out of memory`
after about 2 s at only 2.2 GB resident memory, on a machine with 15 GB.

Fix (needs root; lost at a container restart): `echo 1048576 > /proc/sys/vm/max_map_count`
