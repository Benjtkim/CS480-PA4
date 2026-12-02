/*

    Fragment shader for PA4

    :author: micou(Zezhou Sun), Daniel Scrivener
    :version: 2025.11.12

*/

#version 330 core

// if you change this, make sure you update GLProgram.py!
#define MAX_LIGHT_NUM 20
#define PI 3.1415926538

struct Material {
    vec4 ambient;
    vec4 diffuse;
    vec4 specular;
    float highlight;
};

struct Light{
    vec3 position;
    vec4 color;

    bool currentlyOn;
    bool infiniteOn;
    vec3 infiniteDirection;
    
    bool spotOn;
    vec3 spotDirection;
    vec3 spotRadialFactor; // quadratic polynomial coeffs.
    float spotAngleLimit;
    float spotAngularExponent;
};

in vec3 vPos;
in vec3 vColor;
smooth in vec3 vNormal;
in vec2 vTexture;

uniform int renderingFlag;
uniform sampler2D textureImage;

uniform vec3 viewPosition;
uniform Material material;
uniform Light light[MAX_LIGHT_NUM];
uniform vec4 sceneAmbient;

uniform bool imageFlag;
uniform bool normalFlag;
uniform bool faceFlag;
uniform vec3 iResolution;
uniform vec3 iMouse;
uniform float iTime;
out vec4 FragColor;


void mainImage( out vec4 fragColor, in vec2 fragCoord )
{
    ////////// BONUS Course Extra Credit Assignment: SDF visualization and more
    // Requirements:
    //        Implement your advanced rendering techniques in the Fragment shader, 
    //        such as Signed Distance Field (SDF) visualization. Check description for more details.
    vec3 col = vec3(0.0, 0.8, 0.6);
    fragColor = vec4(col,1.0);
}

void main()
{

    int rFlagCopy = renderingFlag;
    if (imageFlag){
        mainImage(FragColor, gl_FragCoord.xy);
        return;
    } else if (normalFlag) {
        // forces all objects to drawn with "normal" rendering
        rFlagCopy = (0x1 << 3); // normal
    } else if (faceFlag) {
        // forces all objects to drawn with "orientation" rendering
        rFlagCopy = (0x1 << 6); // orientation
    }

    // These three lines are meaningless, they're just here to prevent GLSL
    // from optimizing out our attributes
    vec4 placeHolder = vec4(vPos+vColor+vNormal+vec3(vTexture, 1), 0);
    FragColor = -1 * abs(placeHolder);
    FragColor = clamp(FragColor, 0, 1);
    
    vec4 results[8];
    for(int i=0; i<8; i+=1)
        results[i]=vec4(0.0);
    int ri=0;
    
    ////////// BONUS 7: Normal Mapping
    // Requirements:
    //   1. Perform the same steps as Texture Mapping (TODO 6), except that instead of using the image for
    //   vertex color, use it to modify the normals.
    //   2. Use the input normal map ("./assets/normalmap.jpg") on both the sphere and the torus.
    //   3. Compute tangent and bitangent vectors for the sphere and torus vertices, append them to
    //   self.vertices, and pass them to the vertex shader by modifying the VAO.
    //   4. Build the TBN matrix for each point in the vertex shader. Here, replace the normal with
    //   TBN * normalize(normalmap(u, v).rgb) and use the modified normal in your lighting calculations.
    
    // Reserved for illumination rendering, routing name is "lighting" or "illumination"
    if ((rFlagCopy >> 0 & 0x1) == 1){
        vec4 result = vec4(vColor, 1.0);

        ////////// TODO 3: Illuminate your meshes
        // Requirements:
        //   Use the illumination equations we learned in the lecture to implement components for Diffuse, 
        //   Specular, and Ambient. You'll implement the missing part in the Fragment shader source code.
        //   This part will be implemented in OpenGL Shading Language. Your code should iterate through
        //   all lights in the Light array, computing the contribution from each light source.
        //   * Use the material properties (ambient, diffuse, specular coefficients & specular exponent)
        //   in your calculations. The vertex color (vColor) should NOT contribute to the result.
        //   * Incorporate a fixed amount of ambient illumination (sceneAmbient) as a property of
        //   each scene (TODO 5).
        
        ////////// TODO 4: Set up lights
        // Requirements:
        //   * Use the Light struct which is defined above and the provided Light class to implement 
        //   illumination equations for 3 different light sources: Point light, Infinite light, 
        //   Spotlight with radial and angular attenuation
        //   * In the Sketch.py file Interrupt_Keyboard method (see TODO 4 there), bind keyboard interfaces
        //   that allow the user to toggle on/off specular, diffuse, and ambient with keys S, D, A.

        // The final illumination value will be the sums of I_amb, 
        // I_diff, and I_spec. I_amb can simply be set to sceneAmbient * material.ambient
        // since it's not a value that needs to be accumulated across all the lights.
        // I_diff and I_spec do need to be accumulated, however, so they both start off as 
        // vec4(0.0).

        vec4 I_amb = sceneAmbient * material.ambient;
        vec4 I_diff = vec4(0.0);
        vec4 I_spec = vec4(0.0);

        // The normal to each material as well as the view_direction doesn't depend
        // on the lights, so they can be initialized up here.
        vec3 normal = normalize(vNormal);

        // The view_direction is simply the normalized vector from
        // vPos to viewPosition.
        vec3 view_direction = normalize(viewPosition - vPos);

        // For each light, 
        for (int i=0; i < MAX_LIGHT_NUM; i+=1) {

            // If the light is off, nothing should be added to I_diff 
            // or I_spec.
            if (!light[i].currentlyOn) {
                continue;
            }
            
            // The direction of the light will depend on if it is or is not an infinite light.
            // If it is an infinite light, simply normalize the direction of the given vector.
            // If it isn't, calculate the direction as so. The light_direction and reflection vectors
            // will be needed for each light regardless of the kind of light it is, so 
            // calculate them here before finding the kind of light.

            vec3 light_direction;
            if (light[i].infiniteOn) {
                light_direction = normalize(light[i].infiniteDirection);
            } else {
                light_direction = normalize(light[i].position - vPos);
            }

            // Equation for the reflection vector as given in lecture.
            vec3 reflection_vector = normalize(2 * (dot(normal, light_direction)) * normal - light_direction);

            if (light[i].infiniteOn || (!light[i].infiniteOn && !light[i].spotOn)) {
                if (dot(normal, light_direction) > 0) {

                    // From the equations for diffuse lighting given in lecture.
                    I_diff += material.diffuse * light[i].color * dot(normal, light_direction);
                }

                if (dot(normal, light_direction) > 0 && dot(view_direction, reflection_vector) > 0) {'

                    // From the equations for specular lighting given in lecture.
                    I_spec += material.specular * light[i].color * pow(dot(view_direction, reflection_vector), 
                        material.highlight);
                }
            }

            if (light[i].spotOn) {

                // If the light is a spotlight, the program needs to figure out if an object
                // is inside or outside the cone it illuminates. We do this by finding
                // the vector from the light to the object, then the spot direction of the light,
                // before checking to see if the cosine of the angle between them is less than 
                // the cosine of the spotAngleLimit.
                vec3 v_obj = normalize(vPos - light[i].position);
                vec3 v_l = normalize(light[i].spotDirection);
                if (dot(v_obj, v_l) < cos(light[i].spotAngleLimit * (PI / 180))) {
                    continue;
                }

                // From the equations for radial and angular attenuation given in lecture.
                float distanceFromLight = length(light[i].position - vPos);
                float rad_atten = 1.0 / (
                    light[i].spotRadialFactor.x + 
                    light[i].spotRadialFactor.y * distanceFromLight + 
                    light[i].spotRadialFactor.z * distanceFromLight * distanceFromLight
                );
                float ang_atten = pow(dot(v_obj, v_l), light[i].spotAngularExponent);

                if (dot(normal, light_direction) > 0) {
                    I_diff += rad_atten * ang_atten * material.diffuse * light[i].color * dot(normal, light_direction);
                }

                if (dot(normal, light_direction) > 0 && dot(view_direction, reflection_vector) > 0) {
                    I_spec += rad_atten * ang_atten * material.specular * light[i].color * 
                    pow(dot(view_direction, reflection_vector), material.highlight);
                }
            }
        }

        vec4 illumination = I_amb + I_diff + I_spec;
        illumination = clamp(illumination, 0.0, 1.0);
 
        results[ri] = illumination;
        ri+=1;
    }
    
    // Reserved for rendering with vertex color, routing name is "vertex"
    if ((rFlagCopy >> 1 & 0x1) == 1){
        results[ri] = vec4(vColor, 1.0);
        ri+=1;
    }
    
    // Reserved for rendering with fixed color, routing name is "pure"
    if ((rFlagCopy >> 2 & 0x1) == 1){
        results[ri] = vec4(0.5, 0.5, 0.5, 1.0);
        ri+=1;
    }
    
    // Reserved for normal rendering, routing name is "normal"
    if ((rFlagCopy >> 3 & 0x1) == 1){
    
        ////////// TODO 2: Set Normal Rendering
        // Requirements:
        //   As a visual debugging mode, you'll implement a rendering mode that visualizes the vertex normals 
        //   with color information. In Fragment Shader, use the vertex normal as the vertex color 
        //   (i.e. the rgb values come from the xyz components of the normal). The value for each dimension in 
        //   vertex normal will be in the range -1 to 1. You will need to offset and rescale them to the 
        //   range 0 to 1.

        // Simply have to get the elements and use the elements within the vNormal vector.
        float first = vNormal.x * 0.5 + 0.5;
        float second = vNormal.y * 0.5 + 0.5;
        float third = vNormal.z * 0.5 + 0.5;
        results[ri] = vec4(first, second, third, 1.0);
        ri+=1;
    }
    
    // Reserved for artist rendering, routing name is "artist"
    if ((rFlagCopy >> 5 & 0x1) == 1){
        // unused 
        results[ri] = vec4(0.5, 0.5, 0.5, 1.0);
        ri+=1;
    }
    
    // Reserved for some front/back face rendering, routing name is "orientation"
    if ((rFlagCopy >> 6 & 0x1) == 1){
        float intens = max((sqrt(vColor.x) + sqrt(vColor.y) + sqrt(vColor.z)) / 3, 0.33);
        if (gl_FrontFacing) {
            results[ri] = vec4(0.0, intens, 0.0, 1.0);
        } else {
            results[ri] = vec4(intens, 0.0, 0.0, 1.0);
        }
        ri+=1;
    }
    
    // Reserved for texture mapping, get point color from texture image and texture coordinates
    // Routing name is "texture"
    if ((rFlagCopy >> 8 & 0x1) == 1){
        results[ri] = texture(textureImage, vTexture);
        ri+=1;
    }
    
    // Mix all results in results array
    vec4 outputResult=vec4(0.0);
    for(int i=0; i<ri; i++){
        outputResult += results[i]/ri;
    }
    FragColor = outputResult;
}