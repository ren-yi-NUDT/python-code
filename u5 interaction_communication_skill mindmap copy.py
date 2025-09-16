from pyecharts import options as opts
from pyecharts.charts import Tree

# 根据你的内容构建思维导图数据结构
data = [
    {
        "name": "Uncertainty Reduction Theory (URT)",
        "children": [
            {
                "name": "Types of Uncertainty",
                "children": [
                    {"name": "Cognitive Uncertainty"},
                    {"name": "Behavioral Uncertainty"}
                ]
            },
            {
                "name": "Procedures to Reduce Uncertainty",
                "children": [
                    {"name": "Proactive Approach"},
                    {"name": "Retroactive Procedure"}
                ]
            },
            {
                "name": "Stages of Uncertainty Reduction",
                "children": [
                    {"name": "Entry Stage\n(Observing norms, demographic info)"},
                    {"name": "Personal Stage\n(Sharing sensitive information)"},
                    {"name": "Exit Stage\n(Relationship evaluation)"}
                ]
            },
            {
                "name": "Principal Axioms",
                "children": [
                    {"name": "Verbal Communication"},
                    {"name": "Nonverbal Warmth"},
                    {"name": "Information Seeking"},
                    {"name": "Intimacy Level"},
                    {"name": "Reciprocity"},
                    {"name": "Similarity"},
                    {"name": "Liking"}
                ]
            },
            {
                "name": "Strategies",
                "children": [
                    {"name": "Passive Strategy\n(e.g., social media observation)"},
                    {"name": "Active Strategy\n(e.g., third-party inquiry)"},
                    {"name": "Interactive Strategy\n(e.g., direct questions)"}
                ]
            }
        ]
    }
]

# 生成可视化思维导图
tree = (
    Tree(init_opts=opts.InitOpts(width="1500px", height="800px"))
    .add("", data,
         orient="LR",  # 方向：从左到右
         symbol="roundRect",  # 节点形状
         symbol_size=30,
         label_opts=opts.LabelOpts(
             position="top",
             color="black",
             font_size=14,
             font_style="italic"
         )
         
        )
    .set_global_opts(title_opts=opts.TitleOpts(title="Uncertainty Reduction Theory"))
)

# 生成HTML文件
tree.render("uncertainty_reduction_mindmap.html")