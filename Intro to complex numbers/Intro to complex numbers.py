from manim import *
from manim.opengl import *
from manim_interactive import *
from types import FrameType
import manim.scene.scene as manim_scene

manim_scene.FrameType = FrameType

config.pixel_height = 1920
config.pixel_width = 1080
config.frame_rate = 60
config.frame_height = 16
config.frame_width = 9


class ComplexScene(Scene):
    def construct(self):
        # 1. Title & standard form anatomy
        Topic = Tex("Complex Numbers").scale(1.3).to_edge(UP).shift(DOWN * 0.5)
        self.play(Write(Topic))

        Z_first_equation = MathTex(r"z", r"=", r"a", r"+", r"i", r"b").scale(0.7).next_to(Topic, DOWN * 3.5)
        Z_first_equation.get_part_by_tex("a").set_color(RED_A)
        Z_first_equation.get_part_by_tex("b").set_color(GREEN)
        self.play(Write(Z_first_equation))

        # Imaginary unit
        i_part = Z_first_equation.get_part_by_tex("i")
        i_text = Tex("The imaginary unit").scale(0.6).next_to(i_part, DOWN * 4)
        i_eq = MathTex(r"i^2 = -1").scale(0.6).next_to(i_text, DOWN)

        self.play(Wiggle(i_part, scale_value=1.4))
        self.play(Write(i_text), Write(i_eq))
        self.play(FadeOut(i_eq), FadeOut(i_text))

        # Real part
        a_part = Z_first_equation.get_part_by_tex("a")
        a_text = Tex("The real part").scale(0.6).next_to(a_part, DOWN * 4)
        a_eq = MathTex(r"\text{Re}(z) =", r"a").scale(0.6).next_to(a_text, DOWN)
        a_eq.set_color_by_tex("a", RED_A)

        self.play(Wiggle(a_part, scale_value=1.35))
        self.play(Write(a_text), Write(a_eq))
        self.play(FadeOut(a_eq), FadeOut(a_text))

        # Imaginary part
        b_part = Z_first_equation.get_part_by_tex("b")
        b_text = Tex("The imaginary part").scale(0.6).next_to(b_part, DOWN * 4)
        b_eq = MathTex(r"\text{Im}(z) =", r"b").scale(0.6).next_to(b_text, DOWN)
        b_eq.set_color_by_tex("b", GREEN)

        self.play(Wiggle(b_part, scale_value=1.35))
        self.play(Write(b_text), Write(b_eq))
        self.play(FadeOut(b_eq), FadeOut(b_text))

        self.play(FadeOut(Z_first_equation), FadeOut(Topic))

        # 2. Complex plane setup
        axes = Axes(x_range=[-7, 7], y_range=[-7, 7], x_length=7.5, y_length=9, axis_config={"color": WHITE})
        x_label = axes.get_x_axis_label("Re").scale(0.85)
        y_label = axes.get_y_axis_label("Im").scale(0.85)

        self.play(Create(axes), run_time=0.6)
        self.wait(0.5)
        self.play(Write(x_label), Write(y_label))
        self.wait(0.5)

        # Coordinates & vectors
        origin = np.array([0, 0, 0])
        Z_position = (1.5, 2, 0)
        end_position_Z = np.array([1.5, 2, 0])
        Z_angle_value = np.arctan2(2, 1.5)

        a_position = (1.5, 0, 0)
        b_position = (0, 2, 0)
        c_position = np.array([3, 0, 0])
        d_position = np.array([0, 4, 0])

        Z = Arrow(start=ORIGIN, end=Z_position, buff=0)
        Z_conjugate = Arrow(start=ORIGIN, end=Z_position, buff=0)
        Z_little = Arrow(start=ORIGIN, end=(0.3, 0.4, 0), buff=0)
        Z_conjugate_little = Arrow(start=ORIGIN, end=(0.3, -0.4, 0), buff=0)

        a_label = Tex("a", color=RED_A).move_to(a_position).shift(DOWN * 0.25).scale(0.85)
        b_label = Tex("b", color=GREEN).move_to(b_position).shift(LEFT * 0.25).scale(0.85)
        c_label = Tex("2a", color=BLUE).move_to(c_position).shift(DOWN * 0.25).scale(0.70)
        d_label = Tex("2b", color=BLUE).move_to(d_position).shift(LEFT * 0.25).scale(0.70)

        a_line = Line(start=a_position, end=Z_position, stroke_width=2)
        b_line = Line(start=b_position, end=Z_position, stroke_width=2)

        # 3. Plotting z & calculating modulus |z|
        self.play(Write(a_label), Write(b_label))
        self.play(Create(a_line), Create(b_line))
        self.play(Create(Z))

        shift_b = a_position - origin
        shift_b_line = origin - b_position
        self.play(b_line.animate.shift(shift_b_line), run_time=1.5)
        self.play(b_label.animate.shift(shift_b + RIGHT * 0.4), run_time=1.5)

        Z_modulus_label = MathTex(r"|z|").scale(0.6).shift(Z.get_center() + LEFT * 0.3 + UP * 0.25)
        self.play(Write(Z_modulus_label))

        Z_modulus_equation = MathTex(r"|z|", r"=", r"\sqrt{", r"a", r"^2", r"+", r"b", r"^2}").scale(0.6).to_corner(UR).shift(DOWN * 1.5)
        Z_modulus_equation.set_color_by_tex("a", RED_A)
        Z_modulus_equation.set_color_by_tex("b", GREEN)

        self.play(Write(Z_modulus_equation[0]))
        self.wait(0.2)
        self.play(
            Write(Z_modulus_equation[1]),
            Write(Z_modulus_equation[2]),
            Write(Z_modulus_equation[3]),
            Write(Z_modulus_equation[4]),
            Write(Z_modulus_equation[5]),
            Write(Z_modulus_equation[6]),
            Write(Z_modulus_equation[7]),
        )
        self.wait(0.5)

        self.play(FadeOut(Z_modulus_equation), FadeOut(Z_modulus_label))
        self.play(b_line.animate.shift(-shift_b_line), run_time=1.5)
        self.play(b_label.animate.shift(-shift_b - RIGHT * 0.4), run_time=1.5)
        self.play(FadeOut(a_line), FadeOut(b_line))

        # 4. Argument Arg(z) & angle theta
        Z_label = MathTex(r"z", r"=", r"a", r"+", r"i", r"b").scale(0.6).move_to(Z.get_end()).shift(UR * 0.5)
        Z_label[2].set_color(RED_A)
        Z_label[5].set_color(GREEN)

        self.play(Write(Z_label[0]))
        self.wait(0.2)
        self.play(
            Write(Z_label[1]),
            Write(Z_label[2]),
            Write(Z_label[3]),
            Write(Z_label[4]),
            Write(Z_label[5]),
        )

        Z_angle = Angle(axes.x_axis, Z_little, stroke_width=4)
        self.play(Create(Z_angle))

        Z_angle_label = MathTex(r"\theta", stroke_width=1).scale(0.8).next_to(Z_angle, UP * 0.05 + RIGHT * 0.6)
        self.play(Create(Z_angle_label))

        Arg_Z_equation = MathTex(r"Arg(z)=", r"\theta", r"=\tan^{-1}( ", r"b", r"/", r"a", r")").scale(0.6).to_corner(UR).shift(DOWN * 1.5)
        Arg_Z_equation.set_color_by_tex("b", GREEN)
        Arg_Z_equation.set_color_by_tex("a", RED_A)

        self.play(
            Write(Arg_Z_equation[0]),
            Write(Arg_Z_equation[1]),
        )
        self.wait(0.1)
        self.play(
            Write(Arg_Z_equation[2]),
            Write(Arg_Z_equation[3]),
            Write(Arg_Z_equation[4]),
            Write(Arg_Z_equation[5]),
            Write(Arg_Z_equation[6]),
        )

        Arg_Z_range = MathTex(r"Arg(", r"z", r")", r" \in  (-\pi, \pi]").scale(0.6).next_to(Arg_Z_equation, DOWN)
        self.play(Write(Arg_Z_range))

        # 5. Complex conjugate & Arg(\bar{z})
        self.play(Create(Z_conjugate))
        self.play(Rotate(Z_conjugate, angle=-2 * Z_angle_value, about_point=ORIGIN))

        Z_conjugate_position = np.array([1.5, -2, 0])
        Z_conjugate_label = MathTex(r"\bar{z}", r"=", r"a", r"-", r"i", r"b").scale(0.6).move_to(Z_conjugate_position).shift(RIGHT * 0.75)
        Z_conjugate_label[2].set_color(RED_A)
        Z_conjugate_label[5].set_color(GREEN)

        self.play(Write(Z_conjugate_label[0]))
        self.play(
            Write(Z_conjugate_label[1]),
            Write(Z_conjugate_label[2]),
            Write(Z_conjugate_label[3]),
            Write(Z_conjugate_label[4]),
            Write(Z_conjugate_label[5]),
        )

        Z_conjugate_angle = Angle(Z_conjugate_little, axes.x_axis, stroke_width=4)
        self.play(Create(Z_conjugate_angle))

        Z_conjugate_angle_label = MathTex(r"\phi", stroke_width=1).scale(0.75).next_to(Z_conjugate_angle, RIGHT * 0.55).shift(DOWN * 0.01)
        self.play(Write(Z_conjugate_angle_label))

        Arg_Z_conjugate_equation = MathTex(r"Arg(\bar{z})=", r"\phi", r"=\tan^{-1}(- ", r"b", r"/", r"a", r")").scale(0.6).to_corner(UL).shift(DOWN * 1.5)
        Arg_Z_conjugate_equation.set_color_by_tex("b", GREEN)
        Arg_Z_conjugate_equation.set_color_by_tex("a", RED_A)

        self.play(
            Write(Arg_Z_conjugate_equation[0]),
            Write(Arg_Z_conjugate_equation[1]),
        )
        self.wait(0.1)
        self.play(
            Write(Arg_Z_conjugate_equation[2]),
            Write(Arg_Z_conjugate_equation[3]),
            Write(Arg_Z_conjugate_equation[4]),
            Write(Arg_Z_conjugate_equation[5]),
            Write(Arg_Z_conjugate_equation[6]),
        )

        Arg_Z_Z_conjugate_group = VGroup(Arg_Z_conjugate_equation, Arg_Z_equation, Arg_Z_range)
        Arg_Z_Z_conjugate_equation = MathTex(r"Arg(\bar{z}) =", r"-Arg(z)").to_edge(UP).scale(0.6)
        self.play(FadeTransform(Arg_Z_Z_conjugate_group, Arg_Z_Z_conjugate_equation), run_time=0.4)
        self.wait()
        self.remove(Arg_Z_Z_conjugate_equation)

        # 6. Conjugate addition & subtraction identities
        self.remove(Z_label, Z_conjugate_label, Z_conjugate_angle, Z_conjugate_angle_label)

        shift_Z = end_position_Z - origin
        self.play(Z_conjugate.animate.shift(shift_Z), run_time=1.5)

        self.play(Write(c_label))
        Z_plus_Z_conjugate_equation = MathTex(r"z + \bar{z} = 2a = 2Re(z)").scale(0.7).to_edge(UP + RIGHT * 0.5).shift(DOWN * 0.5)
        self.play(Write(Z_plus_Z_conjugate_equation))
        self.play(FadeOut(c_label), FadeOut(Z_plus_Z_conjugate_equation))

        self.play(Rotate(Z_conjugate, angle=PI, about_point=Z_position), run_time=1.5)
        self.play(Write(d_label))
        Z_minus_Z_conjugate_equation = MathTex(r"z - \bar{z} = 2ib = 2iIm(z)").scale(0.7).to_edge(UP + RIGHT * 0.5).shift(DOWN * 1.5)
        self.play(Write(Z_minus_Z_conjugate_equation))
        self.play(FadeOut(d_label), FadeOut(Z_minus_Z_conjugate_equation))

        # 7. Polar transition & scene cleanup
        Z_polar_label = MathTex(r"(|Z|, \theta)").scale(0.6).move_to(Z.get_end()).shift(UR * 0.5)
        self.play(FadeOut(Z_conjugate), FadeOut(a_label), FadeOut(b_label))
        self.play(Create(Z_polar_label))
        self.play(FadeOut(Z_polar_label, Z_angle, Z_angle_label, Z))
        self.play(FadeOut(axes, x_label, y_label))
        self.wait(0.3)

        self.embed()









