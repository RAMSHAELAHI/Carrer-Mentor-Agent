# tools/roadmap_tool.py

from agents import function_tool # type: ignore

@function_tool
def get_career_roadmap(career: str) -> str:
    """
    Provides a roadmap for a given career field.
    """
    roadmap = {
        "frontend developer": "Learn HTML, CSS, JavaScript, then move on to React. Build portfolio projects. Master Git and basic testing.",
        "data scientist": "Master Python, Pandas, Machine Learning, and real-world datasets. Learn SQL. Work on real data problems.",
        "graphic designer": "Master Photoshop, Illustrator, Figma. Learn UI/UX principles. Build a strong portfolio.",
        "ai engineer": "Learn Machine Learning, Deep Learning, TensorFlow/PyTorch. Practice NLP and build AI tools."
    }
    return roadmap.get(career.lower(), "No roadmap found for that field.")
