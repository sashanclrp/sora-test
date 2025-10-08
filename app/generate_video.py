from openai import OpenAI

from app.config import OPENAI_API_KEY

client = OpenAI(api_key=OPENAI_API_KEY)
video = client.videos.create(
    prompt ="""
    Style: High-fashion editorial meets underground club — contrasty neon, filmic grain, shallow DOF, wardrobe with “House swag”: bucket hat, reflective track jacket, chunky white sneakers, neon glow bracelets.
Scene: Small dance floor in a packed loft; the protagonist is baby-like but clearly a stylized performer (chibi-real hybrid). When the bass drops they morph into a confident raver, drop a smooth footwork combo and point at the camera as the crowd goes quiet and then erupts.
Cinematography: Camera shot: medium close → quick cut to wide reaction shot; lens: 50mm virtual lens; lighting: practical LED tubes in frame provide rim and color gels.
Actions: concise 3-beat choreography synced to the bass drop: three micro-steps, one confident chest pop, one spin.
Sound: punchy low-end for drop, filtered white noise riser into drop.
    """,
    model = "sora-2",
    seconds = "12",
    size = "720x1280"
)

print(video)
print(video.id)
