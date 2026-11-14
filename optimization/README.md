# 数值优化练习

```sh
python -m optimization.demo --seed 42
```

运行遗传算法路径搜索和几个小型数值搜索，输出 `results/optimization/summary.json` 与 `convergence.png`。

`genetic_tsp.py` 保留原路径编码与交叉方法，修复精英路线被原地修改的问题。`particle_search.py` 对应原代码中的粒子搜索，`wolf_search.py` 对应原代码中的灰狼式更新；原文件名曾对调，现按实际内容命名。

`sine_search.py`、`beetle_search.py` 和 `polar_search.py` 是课程中的简化搜索实验，**不是论文算法的复现或性能基准**。粒子示例的个体历史最优维护、正余弦幅度调度等仍是原练习的简化实现。输出有限且能运行，不代表所有实验都能稳定收敛到全局最优。

未收录带报告正文的压缩包、重复练习副本，以及混入控制台输出且返回值处理有误的草稿。没有公开原报告中的个人信息。
