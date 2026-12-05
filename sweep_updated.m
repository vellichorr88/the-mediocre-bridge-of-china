function [max_shear, max_moment, V_env, M_env, max_shear_x_location, max_moment_x_location, max_shear_s_location, max_moment_s_location] = sweep_updated(P_axle, axle_offsets, x, L, s_values)

num_locations = length(s_values);
SFDi = zeros(num_locations, length(x)); % 1 SFD for each train location
BMDi = zeros(num_locations, length(x)); % 1 BMD for each train location

for i = 1:num_locations
    s = s_values(i);
    % disp("x = " + s)
    axle_pos = s - axle_offsets;
    on_bridge = (axle_pos >= 0) & (axle_pos <= L);
    if ~any(on_bridge)
        continue
    end

    % loads from axles that are actually on the bridge
    P = zeros(1,6);
    for k = 1:6
        if on_bridge(k)
            P(k) = P_axle(k);
        end
    end

    % left reaction
    R_A = 0;
    for k = 1:6
        R_A = R_A + P(k) * (L - axle_pos(k)) / L;
    end
    % disp(R_A)

    V = R_A * ones(1, length(x));

    % shear forces

    for k = 1:6
        if on_bridge(k)
            for j = 1:length(x)
                if x(j) >= axle_pos(k)
                    V(j) = V(j) - P(k);
                end
            end
        end
    end

    % disp("This is V")
    % disp(V)

    % moments (area under shear)
    M = R_A * x;
    for k = 1:6
        if on_bridge(k)
            % searched up the statics formula for moment because
            % trapezoidal area was not working
            M = M - P(k) * max(x - axle_pos(k), 0);
        end
    end

    % store shear and moment
    SFDi(i,:) = V;
    BMDi(i,:) = M;

end

% this finds the max shear (abs value) and moment in each row of the SFDi and BMDi
abs_SFDi = abs(SFDi);
V_env = max(abs_SFDi, [], 1);
M_env = max(BMDi, [], 1);

% right-to-left crossing is the mirror image of left-to-right
V_env = max(V_env, fliplr(V_env));
M_env = max(M_env, fliplr(M_env));

% find the absolute global max values and their linear indices
[max_shear, shear_linear_idx] = max(abs_SFDi, [], "all");
[max_moment, moment_linear_idx] = max(abs(BMDi), [], "all");

[shear_row, shear_col] = ind2sub(size(abs_SFDi), shear_linear_idx);
[moment_row, moment_col] = ind2sub(size(abs(BMDi)), moment_linear_idx);

% location along the beam section where max occurs
max_shear_x_location = x(shear_col);
max_moment_x_location = x(moment_col);

% train position where max occurs
max_shear_s_location = s_values(shear_row);
max_moment_s_location = s_values(moment_row);

end



%[appendix]{"version":"1.0"}
%---
