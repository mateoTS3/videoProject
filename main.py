from manim import *

# class CircleToSquare(Scene):
#     def construct(self):
#         blue_circle = Circle(color=BLUE, fill_opacity=0.5)
#         green_square = Square(color=GREEN, fill_opacity=0.8)
#         self.play(Create(blue_circle))
        
#         self.play(Transform(blue_circle, green_square))

#         self.play(FadeOut(blue_circle))

#         self.play(Create(green_square))
#         self.play(green_square.animate.shift(UP * 2))
#         self.play(green_square.animate.rotate(PI /4))
#         self.play(green_square.animate.scale(0.5))
#         self.play(green_square.animate.set_fill(RED, opacity=0.5))

class Intro(Scene):
    def construct(self):
        title = Text("Steepest Ascent/Descent with Gradient", font_size=55, color=BLUE)
        subtitle = Text("A video by Mateo Tarango-Sho and Ryan Bhattarai", font_size=30).next_to(title, DOWN)
        
        self.play(Write(title))

        self.play(Write(subtitle))
        self.wait(2)
        
        self.play(FadeOut(title), FadeOut(subtitle))



class Gradient(ThreeDScene):
    def construct(self):
        axes = ThreeDAxes(
            x_range=[-6,6],
            y_range=[-6,6],
            z_range=[-3,3]
        )
        labels = axes.get_axis_labels(x_label="x", y_label="y", z_label="z")

        # SURFACES
        surface = Surface(
            lambda u, v: np.array([
                u,
                v,
                np.sin(u) * np.cos(v)
            ]),
            u_range=[-4, 4],
            v_range=[-4, 4],
            resolution=(8, 8),
            checkerboard_colors=[BLUE_D, BLUE_E],
            fill_opacity=0.8
        )

        surface2 = Surface(
            lambda u, v: np.array([
                u,
                v,
                np.sin(u) * np.cos(v)
            ]),
            u_range=[-4, 4],
            v_range=[-1, 4],
            resolution=(8, 5),
            checkerboard_colors=[BLUE_D, BLUE_E],
            fill_opacity=0.8
        )        

        surface3 = Surface(
            lambda u, v: np.array([
                u,
                v,
                np.sin(u) * np.cos(v)
            ]),
            u_range=[1, 4],
            v_range=[-4, 4],
            resolution=(3, 8),
            checkerboard_colors=[BLUE_D, BLUE_E],
            fill_opacity=0.8
        )            

        # PARTIALS
        curve_x = ParametricFunction(
            lambda t: np.array([t, -1, np.sin(t) * np.cos(-1)]),
            t_range=[-5,5],
            color=RED
        )
        vector_x = Vector([np.cos(1) * np.cos(-1), 0, 0], color=YELLOW).shift(np.array([1, -1, np.sin(1) * np.cos(-1)]))
        tan_x = ParametricFunction(
            lambda t: np.array([1 + t, -1, np.sin(1) * np.cos(-1) + np.cos(1) * np.cos(-1) * t]),
            t_range=[-6,4],
            color=YELLOW
        )

        curve_y = ParametricFunction(
            lambda t: np.array([1, t, np.sin(1) * np.cos(t)]),
            t_range=[-5,5],
            color=RED
        )
        vector_y = Vector([0, np.sin(1) * -np.sin(-1), 0], color=YELLOW).shift(np.array([1, -1, np.sin(1) * np.cos(-1)]))
        tan_y = ParametricFunction(
            lambda t: np.array([1, -1 + t, np.sin(1) * np.cos(-1) + np.sin(1) * -np.sin(-1) * t]),
            t_range=[-5,5],
            color=YELLOW
        )

        grad_vector = Vector([np.cos(1) * np.cos(-1), np.sin(1) * -np.sin(-1), 0], color=YELLOW).shift(np.array([1, -1, np.sin(1) * np.cos(-1)]))
        grad_tan = ParametricFunction(
            lambda t: np.array([1 + np.cos(1) * np.cos(-1) * t, -1 + np.sin(1) * -np.sin(-1) * t, np.sin(1) * np.cos(-1) + (np.sin(1) ** 4 + np.cos(1) ** 4) * t]),
            t_range=[-6,9],
            color=RED
        )





        # ANIMATIONS
        self.play(FadeIn(axes), Write(labels), Create(surface))        
        self.move_camera(
                    phi=45 * DEGREES, 
                    theta=-120 * DEGREES, 
                    zoom=1.2, 
                    run_time=3
                )
        self.wait(2)

        # x partials
        original_surface = surface.copy()
        self.play(Transform(surface, surface2))
        self.play(Create(curve_x))
        self.play(Create(vector_x))
        vector_x_copy = vector_x.copy()
        self.move_camera(
            phi=90 * DEGREES,
            theta=-90 * DEGREES,
            zoom=1.5,
            run_time=1
        ) # Move camera perpendicular to x partial
        self.play(Transform(vector_x, tan_x))
        self.wait(1)
        self.move_camera(   
            phi=45 * DEGREES, 
            theta=-120 * DEGREES, 
            zoom=1.2, 
            run_time=2
        ) # Revert camera position

        # y partials
        self.play(FadeOut(curve_x), FadeOut(vector_x), Transform(surface, surface3))
        self.play(Create(curve_y))
        self.play(Create(vector_y))
        vector_y_copy = vector_y.copy()
        self.move_camera(
            phi=90 * DEGREES,
            theta=-180 * DEGREES,
            zoom=1.5,
            run_time=1
        ) # Move camera perpendicular to y partial
        self.play(Transform(vector_y, tan_y))
        self.wait(1)
        self.move_camera(   
            phi=45 * DEGREES, 
            theta=-120 * DEGREES, 
            zoom=1.2, 
            run_time=2
        ) # Revert camera position

        # zoom on point
        self.play(FadeOut(curve_y), FadeOut(vector_y), Transform(surface, original_surface))
        self.move_camera(
            phi=20 * DEGREES,
            theta=-135 * DEGREES,
            zoom=2,
            frame_center=(1, -1, np.sin(1) * np.cos(-1)),
            run_time=2,
        )
        self.wait(1)

        # show components and gradient vector
        self.play(FadeIn(vector_x_copy), FadeIn(vector_y_copy))
        self.play(Create(grad_vector))
        self.wait(1)
        self.play(Create(grad_tan))

        # move to better angle
        self.move_camera(
            phi=80 * DEGREES,
            theta=1.17974626919 - PI / 2, # Angle perpendicular to direction of gradient vector
            zoom=3,
            run_time=4
        )
        self.wait(2)



class GradientField(ThreeDScene):
    def construct(self):
        
        # Axes
        axes = ThreeDAxes(
            x_range=[-2,2],
            y_range=[-2,2],
            z_range=[-2,2]
        )
        labels = axes.get_axis_labels(x_label="x", y_label="y", z_label="z")
        
        # Surface
        surface = Surface(
            lambda u, v: np.array([
                u,
                v,
                u * v
            ]),
            u_range=[-2, 2],
            v_range=[-2, 2],
            resolution=(8, 8),
            checkerboard_colors=[RED_D, RED_E],
            fill_opacity=0.8
        )
        
        # First three vectors to show gradient at arbitrary points
        v1 = Vector([-1, 0.5, 1 * 1 + 0.5 * 0.5], color=GREEN).shift(np.array([0.5, -1, -0.5]))
        v2 = Vector([-0.5, 1.5, 0.5 * 0.5 + 1.5 * 1.5], color=GREEN).shift(np.array([1.5, -0.5, -0.75]))
        v3 = Vector([0.5, 0.5, 0.5 * 0.5 + 0.5 * 0.5], color=GREEN).shift(np.array([0.5, 0.5, 0.25]))
        v3_neg = Vector([-0.5, -0.5, -0.5 * 0.5 - 0.5 * 0.5], color=BLUE).shift(np.array([0.5, 0.5, 0.25]))
        v3_copy = v3.copy()
        
        # Vector field of gradient vectors
        three_d_field = []
        for i in range(9):
            for j in range(9):
                p_x = -2 + i / 2
                p_y = -2 + j / 2
                three_d_field.append(Vector([p_y / 4, p_x / 4, (p_x * p_x + p_y * p_y) / 4], color=GREEN).shift(np.array([p_x, p_y, p_x * p_y])))

        two_d_field = []
        for i in range(9):
            for j in range(9):
                p_x = -2 + i / 2
                p_y = -2 + j / 2
                two_d_field.append(Vector([p_y / 4, p_x / 4, 0], color=GREEN).shift(np.array([p_x, p_y, 0])))
        
        
        # ANIMATIONS
        self.play(FadeIn(axes), Write(labels), Create(surface))
        self.move_camera(
                    phi=60 * DEGREES, 
                    theta=-75 * DEGREES, 
                    zoom=1.8,
                    run_time=3
                )
        
        # reveal gradient vectors at arbitrary points
        self.play(Write(v1))
        self.wait(1)
        self.play(Transform(v1, v2))
        self.wait(1)
        self.play(Transform(v1, v3))
        self.wait(1)
        self.play(Transform(v1, v3_neg))
        self.wait(1)
        self.play(Transform(v1, v3_copy))
        
        # zoom in on final point
        self.move_camera(
            phi=75 * DEGREES,
            theta=-45 * DEGREES,
            zoom=3,
            frame_center=(0.5, 0.5, 0.25),
            run_time=2
        )
        self.wait(1)
        self.play(FadeOut(v1))
        
        # Switch angle to view gradient field
        self.move_camera(
            phi=20 * DEGREES,
            theta=-80 * DEGREES,
            zoom=1.5,
            frame_center=(0, 0, 0),
            run_time=2
        )
        
        # Make 3D gradient field
        for v in three_d_field:
            self.play(Write(v), run_time=0.02)
        
        self.wait(1)
        
        # Transform to 2D vector field
        self.play(FadeOut(surface))
        for n in range(len(three_d_field)):
            self.play(Transform(three_d_field[n], two_d_field[n]), run_time=0.02)
            
        self.move_camera(
            phi=0 * DEGREES,
            theta=-90 * DEGREES,
            zoom=1.8,
            run_time=2
        )
        self.wait(2)
        
        
        
def recursive_points(f,df,x0,y0,h,n):
        '''
        f: function that returns float
        df: gradient of function that returns np.array of of two vector components
        x0: initial x value
        y0: initial y value
        h: step size
        n: iterate from p_0 to p_n
        '''
    
        # define list of points and add p_0
        points = [np.array([x0, y0, f(x0, y0)])]
    
        # recursively add points to the list
        for i in range(n):
            p = points[-1] # get p(n-1)
            d = df(p[0], p[1]) # get gradient value at p(n-1)
    
            p_new = np.array([p[0] + h * d[0], p[1] + h * d[1], 0]) # add new coordinates
            p_new[2] = f(p_new[0], p_new[1]) # add function value to new point
    
            points.append(p_new)

        return points



class RecursiveSolution(ThreeDScene):
    def construct(self):
        axes = Axes(
            x_range=[-3,3],
            y_range=[-3,3],
        )
        
        surface = Surface(
            lambda u, v: np.array([
                u,
                v,
                (u ** 2 - v ** 2) / 2
            ]),
            u_range=[-3, 3],
            v_range=[-3, 3],
            resolution=(8, 8),
            checkerboard_colors=[RED_D, RED_E],
            fill_opacity=0.8
        )
        
        vectorField2D = VGroup()
        vectorField3D = VGroup()
        for i in [-2.5, -2, -1.5, -1, -0.5, 0, 0.5, 1, 1.5, 2, 2.5]:
            for j in [-2.5, -2, -1.5, -1, -0.5, 0, 0.5, 1, 1.5, 2, 2.5]:
                vectorField2D.add(Vector([i / 4, -j / 4, 0], color=WHITE).shift(np.array([i, j, 0])))
                vectorField3D.add(Vector([i / 4, -j / 4, 0], color=WHITE).shift(np.array([i, j, (i ** 2 - j ** 2) / 2])))

        points_pos = recursive_points(lambda x, y: (x ** 2 - y ** 2) / 2, lambda x, y: np.array([x, -y]), x0=0.5, y0=-1, h=0.2, n=5)
        points_neg = recursive_points(lambda x, y: (x ** 2 - y ** 2) / 2, lambda x, y: np.array([-x, y]), x0=0.5, y0=-1, h=0.2, n=5)
        
        dots_pos = []
        dots_neg = []
        vectors_pos = []
        vectors_neg = []
        
        start = Dot([0.5, -1, (0.5 ** 2 - (-1) ** 2) / 2], color=YELLOW, radius=0.05)
        
        for p in points_pos:
            dots_pos.append(Dot(p, color=GREEN_D, radius = 0.02))
            vectors_pos.append(Vector([p[0] / 5, -p[1] / 5, 0], color=GREEN_E).shift(np.array([p[0], p[1], p[2]])))
            
        for p in points_neg:
            dots_neg.append(Dot(p, color=BLUE_D, radius = 0.02))
            vectors_neg.append(Vector([-p[0] / 5, p[1] / 5, 0], color=BLUE_E).shift(np.array([p[0], p[1], p[2]])))
            


        # ANIMATIONS
        
        # create vector field from surface
        self.move_camera(
            phi=40 * DEGREES,
            theta=-60 * DEGREES,
            zoom=1,
            run_time=0.1
        )
        self.play(Create(surface), Create(axes))
        self.wait(2)
        self.play(Create(vectorField3D))
        self.move_camera(
            phi=0 * DEGREES,
            theta=-90 * DEGREES,
            zoom=1.5,
            run_time=2
        )
        self.play(FadeOut(surface), Transform(vectorField3D, vectorField2D))
        
        # recursive solution
        self.play(Create(start))
        self.wait(2)
        self.move_camera(
            zoom=10,
            frame_center=(points_pos[0][0], points_pos[0][1], 0)
        )
        
        for i in range(len(points_pos) - 1):
            if (i == 0):
                self.wait(1)
                self.play(Create(vectors_pos[i]), run_time=1)
                self.play(Transform(dots_pos[i], dots_pos[i + 1]), run_time=1)
                self.move_camera(
                    frame_center=(points_pos[i + 1][0], points_pos[i + 1][1], 0),
                    run_time=1
                )
                self.wait(1)
            else:
                self.play(Create(vectors_pos[i]), run_time=0.2)
                self.play(Transform(dots_pos[i], dots_pos[i + 1]), run_time=0.2)
                self.move_camera(
                    frame_center=(points_pos[i + 1][0], points_pos[i + 1][1], 0),
                    run_time=0.2
                )
        self.wait(2)
            
        self.move_camera(
            frame_center=(points_neg[0][0], points_neg[0][1], 0)
        )
        for i in range(len(points_neg) - 1):
            self.play(Create(vectors_neg[i]), run_time=0.2)
            self.play(Transform(dots_neg[i], dots_neg[i + 1]), run_time=0.2)
            self.move_camera(
                frame_center=(points_neg[i + 1][0], points_neg[i + 1][1], 0),
                run_time=0.2
            )
        self.wait(2)
        
        # zoom out
        self.move_camera(
            zoom=2,
            frame_center=(0.5, -1, 0)
        )
        self.wait(2)
            

    
def main():
    print("Hello from videoProject!")

if __name__ == "__main__":
    main()