import matplotlib.pyplot as plt
import numpy as np

def koch_curve(x1, y1, x2, y2, level):
    if level == 0:
        return [(x1, y1), (x2, y2)]
    
    dx = x2 - x1
    dy = y2 - y1
    
    x3 = x1 + dx / 3
    y3 = y1 + dy / 3
    
    x5 = x1 + 2 * dx / 3
    y5 = y1 + 2 * dy / 3
    
    x4 = x3 + (x5 - x3) * np.cos(np.pi / 3) - (y5 - y3) * np.sin(np.pi / 3)
    y4 = y3 + (x5 - x3) * np.sin(np.pi / 3) + (y5 - y3) * np.cos(np.pi / 3)
    
    points = []
    points.extend(koch_curve(x1, y1, x3, y3, level - 1)[:-1])
    points.extend(koch_curve(x3, y3, x4, y4, level - 1)[:-1])
    points.extend(koch_curve(x4, y4, x5, y5, level - 1)[:-1])
    points.extend(koch_curve(x5, y5, x2, y2, level - 1))
    
    return points

def koch_snowflake(level):
    x1, y1 = 0, 0
    x2, y2 = 1, 0
    x3, y3 = 0.5, np.sqrt(3) / 2
    
    points = []
    points.extend(koch_curve(x1, y1, x2, y2, level)[:-1])
    points.extend(koch_curve(x2, y2, x3, y3, level)[:-1])
    points.extend(koch_curve(x3, y3, x1, y1, level))
    
    return points

if __name__ == "__main__":
    level = int(input("Введіть рівень рекурсії (0-5): "))
    
    points = koch_snowflake(level)
    
    x_coords = [p[0] for p in points]
    y_coords = [p[1] for p in points]
    
    plt.figure(figsize=(8, 8))
    plt.plot(x_coords, y_coords, 'b-', linewidth=1)
    plt.axis('equal')
    plt.axis('off')
    plt.title(f'Сніжинка Коха (рівень {level})')
    plt.tight_layout()
    plt.show()
