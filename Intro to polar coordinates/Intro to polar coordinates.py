from manim import *

config.pixel_height = 1280
config.pixel_width = 720
config.frame_rate = 60


class VectorSphericalCoordinates(ThreeDScene):
    def construct(self):
        # 1. Scene & vector setup
        axes = ThreeDAxes(x_range=[-4, 4], y_range=[-4, 4], z_range=[-4, 4])
        self.play(Create(axes), run_time=0.6)
        self.wait(0.5)

        self.move_camera(phi=75 * DEGREES, theta=-45 * DEGREES, zoom=1.6)
        self.wait(0.5)

        origin = ORIGIN
        targ_point = np.array([1, 2, 2])
        end_x = np.array([1, 0, 0])
        end_y = np.array([0, 2, 0])
        end_z = np.array([0, 0, 2])
        end_xy = np.array([1, 2, 0])

        V = Arrow3D(start=origin, end=targ_point, resolution=32, color=WHITE)
        Vx = Arrow3D(start=origin, end=end_x, color=RED)
        Vy = Arrow3D(start=origin, end=end_y, color=GREEN)
        Vz = Arrow3D(start=origin, end=end_z, color=BLUE)

        V_text = (
            MathTex(r"\vec{v}")
            .scale(1.2)
            .next_to(V.get_end(), buff=0.1)
            .rotate(87 * DEGREES, axis=X_AXIS)
            .shift(DL * 2 + IN + UP * 2)
        )
        Vx_text = MathTex(r"\vec{v}_x", color=RED).rotate(90 * DEGREES, axis=X_AXIS).shift(OUT * 0.5).scale(0.75)
        Vy_text = MathTex(r"\vec{v}_y", color=GREEN).rotate(90 * DEGREES, axis=X_AXIS).shift(UP * 2.5).scale(0.75)
        Vz_text = MathTex(r"\vec{v}_z", color=BLUE).rotate(90 * DEGREES, axis=X_AXIS).shift(LEFT * 4).scale(0.75)

        V_group = VGroup(V, V_text)
        Vx_group = VGroup(Vx, Vx_text)
        Vy_group = VGroup(Vy, Vy_text)
        Vz_group = VGroup(Vz, Vz_text)

        # 2. 3D vector decomposition
        self.play(GrowFromPoint(V, point=origin), rate_func=smooth)
        self.play(Write(V_text))

        self.play(
            GrowFromPoint(Vx, point=origin),
            GrowFromPoint(Vy, point=origin),
            GrowFromPoint(Vz, point=origin),
            rate_func=smooth,
            run_time=2,
        )

        def update_position_Vx(label):
            label.next_to(Vx.get_center(), DOWN * 1.25, buff=0.1)
        def update_position_Vy(label):
            label.next_to(Vy.get_center(), LEFT * 2, buff=0.1)
        def update_position_Vz(label):
            label.next_to(Vz.get_center(), UP * 3, buff=0.1)

        Vx_text.add_updater(update_position_Vx)
        Vy_text.add_updater(update_position_Vy)
        Vz_text.add_updater(update_position_Vz)

        self.play(Write(Vx_text))
        self.play(Write(Vy_text))
        self.play(Write(Vz_text))

        self.play(
            FadeOut(Vz_text, run_time=0.75),
            Unwrite(V_text, run_time=0.5),
        )
        Vx_text.remove_updater(update_position_Vx)
        Vy_text.remove_updater(update_position_Vy)
        Vz_text.remove_updater(update_position_Vz)

        # 3. 2D XY-plane projection (theta)
        self.move_camera(phi=0 * DEGREES, theta=-90 * DEGREES, zoom=1.75, run_time=2)

        self.play(Vx_text.animate.rotate(-90 * DEGREES, axis=X_AXIS))
        self.play(Vy_text.animate.rotate(-90 * DEGREES, axis=X_AXIS))

        def update_position_Vy_new(label):
            label.next_to(Vy.get_center(), RIGHT, buff=0.3)
        Vx_text.add_updater(update_position_Vx)
        Vy_text.add_updater(update_position_Vy)

        self.play(Vy.animate.shift(end_x - origin), run_time=1)
        Vy_text.remove_updater(update_position_Vy)
        self.wait(0.5)
        self.play(ReplacementTransform(Vy_text, Vy_text.add_updater(update_position_Vy_new)))

        # Draw theta angle arc
        vertex = V.get_start()
        arc_p1 = vertex + (Vx.get_end() - vertex) * 0.25
        arc_p2 = vertex + (V.get_end() - vertex) * 0.2

        theta_arc = ArcBetweenPoints(arc_p1, arc_p2, radius=0.5).set_color(RED_E)
        theta_label = MathTex(r"\theta", color=RED_E).scale(0.75)
        theta_label.move_to(theta_arc.point_from_proportion(0.5)).shift(UP * 0.2 + RIGHT * 0.2)

        self.play(Create(theta_arc), run_time=0.75)
        self.play(Write(theta_label))

        Vxy_text = (
            MathTex(r"\vec{v}_{xy}", color=YELLOW)
            .scale(0.8)
            .next_to(V.get_center(), LEFT, buff=1)
            .next_to(Y_AXIS, RIGHT, buff=0.6)
            .shift(LEFT + UP * 0.4)
        )
        self.play(Write(Vxy_text))

        eq1 = MathTex(r"\vec{v}_{xy}^2", r"=", r"\vec{v}_x^2 ", r"+", r" \vec{v}_y^2").scale(0.8).to_edge(UP).shift(RIGHT * 2)
        eq1.set_color_by_tex(r"\vec{v}_x^2", RED)
        eq1.set_color_by_tex(r"\vec{v}_y^2", GREEN)

        eq2 = MathTex(r"\vec{v}_{xy}", r"=", r"\sqrt{\vec{v}_x^2", r"+", r"\vec{v}_y^2}").scale(0.8).to_edge(UP).shift(RIGHT * 2)
        eq2.set_color_by_tex(r"\vec{v}_x^2", RED)
        eq2.set_color_by_tex(r"\vec{v}_y^2", GREEN)

        self.play(Write(eq1))
        self.play(ReplacementTransform(eq1, eq2))
        self.wait()
        self.play(eq2.animate.shift(UP * 3))

        eq3 = MathTex(r"\cos\theta = \frac{\vec{v}_x}{\vec{v}_{xy}}").scale(0.8).to_edge(UP).shift(RIGHT * 2)
        eq4 = MathTex(r"\vec{v}_x = \vec{v}_{xy}\cos\theta").scale(0.8).to_edge(UP).shift(RIGHT * 2)
        self.play(Create(eq3))
        self.play(ReplacementTransform(eq3, eq4))
        self.play(eq4.animate.next_to(eq2, DOWN * 0.5, buff=0.3))

        eq5 = MathTex(r"\sin\theta = \frac{\vec{v}_y}{\vec{v}_{xy}}").scale(0.8).to_edge(UP).shift(RIGHT * 2)
        eq6 = MathTex(r"\vec{v}_y = \vec{v}_{xy}\sin\theta").scale(0.8).to_edge(UP).shift(RIGHT * 2)
        self.play(Create(eq5))
        self.play(ReplacementTransform(eq5, eq6))
        self.play(eq6.animate.next_to(eq4, DOWN * 0.5, buff=0.8))

        self.play(
            FadeOut(eq2, run_time=0.6),
            FadeOut(eq4, run_time=0.6),
            FadeOut(eq6, run_time=0.6),
            FadeOut(Vxy_text, run_time=0.6),
        )
        self.play(FadeOut(theta_label), FadeOut(theta_arc))

        # 4. 3D spherical projection (phi & rho)
        V_text1 = (
            MathTex(r"\vec{v}")
            .next_to(V, UL)
            .rotate(60 * DEGREES, axis=X_AXIS)
            .rotate(20 * DEGREES, axis=Z_AXIS)
            .scale(0.7)
            .shift(DR + IN * 0.1)
        )
        self.add(Vz_text.shift(LEFT * 0.5), V_text1)

        self.play(Vy.animate.shift(origin - end_x), run_time=1)
        Vy_text.remove_updater(update_position_Vy_new)

        self.move_camera(phi=75 * DEGREES, theta=-65 * DEGREES, zoom=1.9)

        Vxy = Arrow3D(start=origin, end=end_xy, resolution=32, color=YELLOW)
        Vxy_text1 = MathTex(r"\vec{v}_{xy}", color=YELLOW).next_to(Vxy, RIGHT).rotate(45 * DEGREES, axis=X_AXIS).scale(0.6)
        def update_position_Vxy(label):
            label.next_to(Vxy, RIGHT * 1.1 + UP * 1.1, buff=0.1)
        Vxy_text1.add_updater(update_position_Vxy)

        self.play(Create(Vxy))
        self.play(Write(Vxy_text1))
        self.wait()
        self.play(FadeOut(Vx_group), FadeOut(Vy_group))

        self.play(Vxy.animate.shift(end_z - origin), run_time=1)
        Vxy_text1.remove_updater(update_position_Vxy)
        self.wait(1)

        # Draw phi angle arc
        vertex = V.get_start()
        arc_p3 = vertex + (end_z - vertex) * 0.4
        arc_p4 = vertex + (V.get_end() - vertex) * 0.2

        phi_arc = ArcBetweenPoints(arc_p3, arc_p4, radius=0.38).set_color(BLUE)
        phi_label = (
            MathTex(r"\phi", color=BLUE)
            .move_to(phi_arc.point_from_proportion(0.5))
            .shift(UP * 0.4 + RIGHT * 0.3)
            .rotate(90 * DEGREES, axis=X_AXIS)
            .shift(UL)
        )
        self.play(Create(phi_arc), run_time=0.75)
        self.play(Write(phi_label))
        self.wait()

        # Magnitude equations
        eq7 = MathTex(r"\vec{v}^2 = \vec{v}_z^2 + \vec{v}_{xy}^2").to_edge(UL).rotate(75 * DEGREES, axis=X_AXIS).scale(0.6).rotate(35 * DEGREES, axis=Z_AXIS)
        eq8 = MathTex(r"\vec{v}^2 = \vec{v}_{x}^2 + \vec{v}_y^2 + \vec{v}_z^2").to_edge(UL).rotate(75 * DEGREES, axis=X_AXIS).scale(0.6).rotate(35 * DEGREES, axis=Z_AXIS)
        eq9 = MathTex(r"|\vec{v}| = \sqrt{\vec{v}_{x}^2 + \vec{v}_y^2 + \vec{v}_z^2}").to_edge(UL).rotate(75 * DEGREES, axis=X_AXIS).scale(0.6).rotate(35 * DEGREES, axis=Z_AXIS)
        eq10 = MathTex(r"\rho = |\vec{v}| = \sqrt{\vec{v}_{x}^2 + \vec{v}_y^2 + \vec{v}_z^2}").to_edge(UL).rotate(75 * DEGREES, axis=X_AXIS).scale(0.6).rotate(35 * DEGREES, axis=Z_AXIS)

        self.play(Create(eq7), run_time=0.6)
        self.play(ReplacementTransform(eq7, eq8))
        self.play(ReplacementTransform(eq8, eq9))
        self.play(ReplacementTransform(eq9, eq10))
        self.play(eq10.animate.shift(OUT * 3))

        # Angle relationship equations
        eq11 = MathTex(r"\vec{v}_z = \rho \cos\phi").to_edge(UL).rotate(75 * DEGREES, axis=X_AXIS).scale(0.6).rotate(35 * DEGREES, axis=Z_AXIS)
        eq12 = MathTex(r"\vec{v}_{xy} = \rho \sin\phi = \frac{\vec{v}_x}{\cos\theta}").to_edge(UL).rotate(75 * DEGREES, axis=X_AXIS).scale(0.6).rotate(35 * DEGREES, axis=Z_AXIS)
        eq13 = MathTex(r"\vec{v}_x = \rho \sin\phi \cos\theta").to_edge(UL).rotate(75 * DEGREES, axis=X_AXIS).scale(0.6).rotate(35 * DEGREES, axis=Z_AXIS)
        eq14 = MathTex(r"\vec{v}_{xy} = \rho \sin\phi = \frac{\vec{v}_y}{\sin\theta}").to_edge(UL).rotate(75 * DEGREES, axis=X_AXIS).scale(0.6).rotate(35 * DEGREES, axis=Z_AXIS)
        eq15 = MathTex(r"\vec{v}_y = \rho \sin\phi \sin\theta").to_edge(UL).rotate(75 * DEGREES, axis=X_AXIS).scale(0.6).rotate(35 * DEGREES, axis=Z_AXIS)

        self.play(Create(eq11), run_time=0.6)
        self.play(eq11.animate.next_to(eq10, IN))
        self.play(Create(eq12))
        self.play(ReplacementTransform(eq12, eq13))
        self.play(eq13.animate.next_to(eq11, IN))
        self.play(Create(eq14))
        self.play(ReplacementTransform(eq14, eq15))
        self.play(eq15.animate.next_to(eq13, IN))
        self.wait()

        self.play(
            FadeOut(eq10),
            FadeOut(eq11),
            FadeOut(eq13),
            FadeOut(eq15),
            FadeOut(V_group),
            FadeOut(Vz_group),
        )

        # 5. Climax & title
        clim1 = MathTex(r"\vec{v}").rotate(45 * DEGREES, axis=X_AXIS).shift(UL * 2)
        clim2 = MathTex(r"= (\vec{v}_x, \vec{v}_y, \vec{v}_z)").rotate(45 * DEGREES, axis=X_AXIS).shift(UL * 2)
        clim3 = MathTex(r"(\rho, \theta, \phi) = ").rotate(45 * DEGREES, axis=X_AXIS).shift(UL * 2)
        clim_group = VGroup(clim1, clim2, clim3)

        self.play(Create(clim1.to_edge(UP)))
        self.play(Create(clim2.next_to(clim1, UR)))
        self.play(Create(clim3.next_to(clim1, DL)))
        self.wait()

        topic = Tex("Polar Coordinates").rotate(45 * DEGREES, axis=X_AXIS).scale(1.2).shift(UL * 2)
        self.play(Write(topic.next_to(clim_group, DOWN)))
