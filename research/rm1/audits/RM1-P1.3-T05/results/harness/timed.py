# Harness only: runs a command, reports wall time and children's peak RSS. Does not touch experiment code.
import subprocess, sys, time, resource
t=time.perf_counter(); rc=subprocess.call(sys.argv[1:]); w=time.perf_counter()-t
ru=resource.getrusage(resource.RUSAGE_CHILDREN)
sys.stderr.write(f"\n[harness] wall_seconds={w:.3f} children_max_rss_kib={ru.ru_maxrss} user_s={ru.ru_utime:.2f} sys_s={ru.ru_stime:.2f} exit={rc}\n"); sys.exit(rc)
