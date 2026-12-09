from manim import *

config.pixel_height = 1280
config.pixel_width = 720
config.frame_rate = 30

class V(ThreeDScene):
    def construct(self):
        # Construct the ThreeDAxes 
        a = ThreeDAxes(x_range=[-4,4], y_range=[-4,4], z_range=[-4,4])
        self.play(Create(a), run_time=0.6)
        self.wait(0.5)

        # Move the camera to show the 3D view
        self.move_camera(phi=75 * DEGREES, theta=-45 * DEGREES, zoom=1.6)
        self.wait(0.5)

        # Create a numpy array for the Origin
        origin = np.array([0,0,0])

        # Create a numpy array for the tip(the component) of the vector V
        targ_point = np.array([1,2,2])

        # Create the main vector
        V = Arrow3D(start=O,end=targ_point,resolution=32, color=WHITE)

        # The X-component of the Vector V
        end_position_X = np.array([1,0,0])
        Vx= Arrow3D(start=O,end=end_position_X, color=RED)

        # The Y-component of the vector V
        end_position_y = np.array([0,2,0])
        Vy = Arrow3D(start=O,end=end_position_y, color=GREEN)

        # The Z-component of the vector v
        end_position_z = np.array([0,0,2])
        Vz = Arrow3D(start=O,end=end_position_z, color=BLUE)

        # Draw the vector V
        self.play(GrowFromPoint(V, point=O), rate_func=smooth)

        # Setup the updater for the position of v
        V_text = MathTex(r"\vec{v}").scale(1.2).next_to(V.get_end(), buff=0.1).rotate(87 * DEGREES , axis=X_AXIS).shift(DL * 2).shift(IN).shift(UP)

        # Apply the updater and label V
        self.play(Write(V_text.shift(UP)))

        # Draw its components
        self.play(
            GrowFromPoint(Vx, point=O),
            GrowFromPoint(Vy, point=O),
            GrowFromPoint(Vz, point=O),
            rate_func=smooth,
            run_time=2
        )

        # Define a function that updates their position to the movement of the vectors
        def update_position_Vx(label):
            label.next_to(Vx.get_center(),DOWN * 1.25, buff=0.1)
        def update_position_Vy(label):
            label.next_to(Vy.get_center(),LEFT * 2, buff=0.1)
        def update_position_Vz(label):
            label.next_to(Vz.get_center(),UP * 3, buff=0.1)

        # define the mathtex of the vectors
        Vx_text = MathTex(r"\vec{v}_x", color=RED).rotate(90 * DEGREES, axis=X_AXIS).shift(OUT * 0.5).scale(0.75)
        Vy_text = MathTex(r"\vec{v}_y", color=GREEN).rotate(90 * DEGREES, axis=X_AXIS).shift(UP * 2.5).scale(0.75)
        Vz_text = MathTex(r"\vec{v}_z", color=BLUE).rotate(90 * DEGREES, axis=X_AXIS).shift(LEFT * 4).scale(0.75)

        # Setup a group containing the vectors and their labels
        V_group = VGroup(V, V_text)
        Vx_group = VGroup(Vx, Vx_text)
        Vy_group = VGroup(Vy, Vy_text) 
        Vz_group = VGroup(Vz, Vz_text)


        # Apply the updaters of the vectors positions
        Vx_text.add_updater(update_position_Vx)
        Vy_text.add_updater(update_position_Vy)
        Vz_text.add_updater(update_position_Vz)  

        # Write the labels      
        self.play(Write(Vx_text))
        self.play(Write(Vy_text))
        self.play(Write(Vz_text))

        # Fade out the label of Vz and unwrite V_text
        self.play(
            FadeOut(Vz_text, run_time=0.75),
            Unwrite(V_text, run_time=0.5),
            )

        # Clear the updaters for Vx_text and Vy_text
        Vx_text.clear_updaters(update_position_Vx)        
        Vy_text.clear_updaters(update_position_Vy)
        Vz_text.clear_updaters(update_position_Vz)


        # Move the camera back into the 2D position
        self.move_camera(phi=0 * DEGREES, theta=-90 * DEGREES, zoom=1.75, run_time=2)

        # Update the new locations by rotating
        self.play(Vx_text.animate.rotate(-90 * DEGREES, axis=X_AXIS))
        self.play(Vy_text.animate.rotate(-90 * DEGREES, axis=X_AXIS))

        # Move Vx to the end_position_y ,and Create the right angle triangle
        def update_position_Vy_new(label):
            label.next_to(Vy.get_center(),RIGHT, buff=0.3)
        Vx_text.add_updater(update_position_Vx)
        Vy_text.add_updater(update_position_Vy)


        shift_vector_y1 = end_position_X - origin
        self.play(Vy.animate.shift(shift_vector_y1), run_time=1)
        Vy_text.clear_updaters(update_position_Vy)
        self.wait(0.5)
        self.play(ReplacementTransform(Vy_text , Vy_text.add_updater(update_position_Vy_new)))

        # 1. Identify the shared vertex where the arrows meet
        vertex = V.get_start() 

        # 2. Extract directions pointing away from that vertex
        dir_Vx = Vx.get_end() - vertex
        dir_V = V.get_end() - vertex

        # 3. Create the arc points by stepping slightly away from the vertex
        arc_p1 = vertex + (dir_Vx * 0.25)
        arc_p2 = vertex + (dir_V * 0.2)

        # 4. Generate the arc simply using these points
        angle_arc = ArcBetweenPoints(arc_p1, arc_p2, radius=0.5).set_color(RED_E)


        # 4. Define and position your math label
        angle_label = MathTex(r"\theta", color=RED_E).scale(0.75)

        # Position it near the arc's midpoint, pushing slightly outward
        angle_label.move_to(angle_arc.point_from_proportion(0.5)).shift(UP * 0.2 + RIGHT * 0.2)

        # 5. Play your animations safely in ThreeDScene
        self.play(Create(angle_arc), run_time=0.75)
        self.play(Write(angle_label))


        # Lable the Vxy 
        d_point = V.get_center()
        Vxy_text = MathTex(r"\vec{v}_{xy}", color=YELLOW).scale(0.8).next_to(d_point, LEFT, buff=1).next_to(Y_AXIS, RIGHT, buff=0.6).shift(LEFT).shift(UP * 0.4)
        self.play(Write(Vxy_text))

        # Setup the latex
        eq1 = MathTex(r"\vec{v}_{xy}^2" , r"=", r"\vec{v}_x^2 ", r"+", r" \vec{v}_y^2" ).scale(0.8).to_edge(UP).shift(RIGHT * 2)
        eq1.set_color_by_tex(r"\vec{v}_x^2", color=RED)
        eq1.set_color_by_tex(r"\vec{v}_y^2", color=GREEN)
        self.play(Write(eq1))

        # Setup eq2 and transform 
        eq2 = MathTex(r"\vec{v}_{xy}" ,r"=" , r"\sqrt{" r"\vec{v}_x^2", r"+", r"\vec{v}_y^2}" ).scale(0.8).to_edge(UP).shift(RIGHT * 2)
        eq2.set_color_by_tex(r"\vec{v}_x^2", color=RED)
        eq2.set_color_by_tex(r"\vec{v}_y^2", color=GREEN)
        
        self.play(ReplacementTransform(eq1, eq2))
        self.wait()
        self.play(eq2.animate.shift(UP * 3))


        # Setup the relationship with the angles
        eq3 = MathTex(r"\cos\theta = \frac{\vec{v_x}}{\vec{v_{xy}}}").scale(0.8).to_edge(UP).shift(RIGHT * 2)
        eq4 = MathTex(r"\vec{v}_x = \vec{v}_{xy}\cos\theta").scale(0.8).to_edge(UP).shift(RIGHT * 2)
        self.play(Create(eq3))
        self.play(ReplacementTransform(eq3, eq4))
        self.play(eq4.animate.next_to(eq2, DOWN * 0.5, buff=0.3))

        eq5 = MathTex(r"\sin\theta = \frac{\vec{v_y}}{\vec{v_{xy}}}").scale(0.8).to_edge(UP).shift(RIGHT * 2)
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
        self.play(
            FadeOut(angle_label),
            FadeOut(angle_arc),
        )

        # Add back the V and Vz labels just before the camera shifting  
        V_text1 = MathTex(r"\vec{v}").next_to(V,UL).rotate(60 * DEGREES, axis=X_AXIS).rotate(20 * DEGREES, axis=Z_AXIS).scale(0.7).shift(DR)
        self.add(Vz_text.shift(LEFT * 0.5))
        self.add(V_text1.shift(IN * 0.1))

        # Return Vy into the previous position
        shift_vector_y2 = O - end_position_X
        self.play(Vy.animate.shift(shift_vector_y2), run_time=1)
        Vy_text.clear_updaters(update_position_Vy) 


        # Move the camera back into the 3D view
        self.move_camera(phi=75 * DEGREES, theta=-65 * DEGREES, zoom=1.9)


        # Setup and plot the Vxy (while removing the Vx and Vy vectors)
        end_position_XY = np.array([1,2,0])
        Vxy = Arrow3D(start=O,end=end_position_XY,resolution=32, color=YELLOW)
        Vxy_text1 = MathTex(r"\vec{v}_{xy}", color=YELLOW).next_to(Vxy, RIGHT).rotate(45 * DEGREES, axis=X_AXIS).scale(0.6)
        def update_position_Vxy(label):
            label.next_to(Vxy, RIGHT * 1.1 + UP * 1.1, buff=0.1)
        Vxy_text1.add_updater(update_position_Vxy)
        self.play(Create(Vxy))
        self.play(Write(Vxy_text1))
        self.wait()
        self.play(
            FadeOut(Vx_group),
            FadeOut(Vy_group),
        )

        # Shift Vxy to the end_position_Z
        shift_vector_XY = end_position_z - O
        self.play(Vxy.animate.shift(shift_vector_XY), run_time=1)
        Vxy_text1.remove_updater(update_position_Vxy)

        self.wait(1)

        vertex = V.get_start()
        angle_axis = np.array([0,0,2])

        # 2. Extract directions pointing away from that vertex
        dir_axis = angle_axis - vertex
        dir_V = V.get_end() - vertex

        # 3. Create the arc points by stepping slightly away from the vertex
        arc_p3 = vertex + (dir_axis * 0.4)
        arc_p4 = vertex + (dir_V * 0.2)

        # 4. Generate the arc simply using these points
        angle_arc1 = ArcBetweenPoints(arc_p3, arc_p4, radius=0.38).set_color(BLUE)

        # 5. Define and position your math label
        angle_label1 = MathTex(r"\phi", color=BLUE)

        # Position it near the arc's midpoint, pushing slightly outward
        angle_label1.move_to(angle_arc1.point_from_proportion(0.5)).shift(UP * 0.4 + RIGHT * 0.3).rotate(90 * DEGREES, axis=X_AXIS).shift(UL)
        self.play(Create(angle_arc1), run_time=0.75)
        self.play(Write(angle_label1))   
        self.wait()

        # Establish the magnitude relationship
        eq7 = MathTex(r"\vec{v}^2 = \vec{v}_z^2 + \vec{v}_{xy}^2").to_edge(UL).rotate(75 * DEGREES, axis=X_AXIS).scale(0.6).rotate(35 * DEGREES,axis=Z_AXIS)
        eq8 = MathTex(r"\vec{v}^2 = \vec{v}_{x}^2 +\vec{v}_y^2+ \vec{v}_z^2 ").to_edge(UL).rotate(75 * DEGREES, axis=X_AXIS).scale(0.6).rotate(35 * DEGREES,axis=Z_AXIS)      
        eq9 = MathTex(r"|\vec{v}| = \sqrt{\vec{v}_{x}^2 +\vec{v}_y^2+ \vec{v}_z^2 }").to_edge(UL).rotate(75 * DEGREES, axis=X_AXIS).scale(0.6).rotate(35 * DEGREES,axis=Z_AXIS)
        eq10 = MathTex(r"\rho =|\vec{v}| = \sqrt{\vec{v}_{x}^2 +\vec{v}_y^2+ \vec{v}_z^2 }").to_edge(UL).rotate(75 * DEGREES, axis=X_AXIS).scale(0.6).rotate(35 * DEGREES,axis=Z_AXIS)
        
        self.play(Create(eq7),run_time=0.6)
        self.play(ReplacementTransform(eq7, eq8))
        self.play(ReplacementTransform(eq8, eq9))
        self.play(ReplacementTransform(eq9, eq10))
        self.play(eq10.animate.shift(OUT * 3))


        # Establish the relationship with the angles 
        eq11 = MathTex(r"\vec{v}_z = \rho  \cos\phi").to_edge(UL).rotate(75 * DEGREES, axis=X_AXIS).scale(0.6).rotate(35 * DEGREES,axis=Z_AXIS)
        eq12 = MathTex(r"\vec{v}_{xy} = \rho sin\phi = \frac{\vec{v}_x}{cos\theta}").to_edge(UL).rotate(75 * DEGREES, axis=X_AXIS).scale(0.6).rotate(35 * DEGREES,axis=Z_AXIS)
        eq13 = MathTex(r"\vec{v}_x = \rho \sin\phi \cos\theta").to_edge(UL).rotate(75 * DEGREES, axis=X_AXIS).scale(0.6).rotate(35 * DEGREES,axis=Z_AXIS)
        eq14 = MathTex(r"\vec{v}_{xy} = \rho \sin\phi= \frac{\vec{v}_y}{\sin\theta}").to_edge(UL).rotate(75 * DEGREES, axis=X_AXIS).scale(0.6).rotate(35 * DEGREES,axis=Z_AXIS)
        eq15 = MathTex(r"\vec{v}_y = \rho \sin\phi \sin\theta").to_edge(UL).rotate(75 * DEGREES, axis=X_AXIS).scale(0.6).rotate(35 * DEGREES,axis=Z_AXIS)
        self.play(Create(eq11),run_time=0.6)
        self.play(eq11.animate.next_to(eq10, IN))
        self.play(Create(eq12))
        self.play(ReplacementTransform(eq12 , eq13))
        self.play(eq13.animate.next_to(eq11, IN))
        self.play(Create(eq14))
        self.play(ReplacementTransform(eq14 , eq15))
        self.play(eq15.animate.next_to(eq13, IN))
        self.wait()
        self.play(
            FadeOut(eq10),
            FadeOut(eq11),
            FadeOut(eq13),
            FadeOut(eq15),
        )


        # Prepare and execute the climax
        Clim1 = MathTex(r"\vec{v}").rotate(45 * DEGREES, axis=X_AXIS).scale(1).shift(UL * 2)
        Clim2 = MathTex(r"= (\vec{v}_x,\vec{v}_y,\vec{v}_z)").rotate(45 * DEGREES, axis=X_AXIS).scale(1).shift(UL * 2)
        Clim3 = MathTex(r" (\rho, \theta , \phi) = ").rotate(45 * DEGREES, axis=X_AXIS).scale(1).shift(UL * 2)
        Clim_group = VGroup(Clim1, Clim2, Clim3)
        self.play(Create(Clim1.to_edge(UP)))
        self.play(Create(Clim2.next_to(Clim1, UR)))
        self.play(Create(Clim3.next_to(Clim1, DL)))
        self.wait()
        TOPic = Tex("Polar Coordinades").rotate(45 * DEGREES, axis=X_AXIS).scale(1.2).shift(UL * 2)
        self.play(Write(TOPic.next_to(Clim_group, DOWN)))








