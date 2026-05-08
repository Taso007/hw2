# Homework 2 Answers
## Task 1: Your First Dockerfile

![ran docker commands](./images/image.png)

---

## Task 2: Layer Caching
### Initial build of both

![bad_docker](./images/image-1.png)

![good_docker](./images/image-2.png)

### Modify only app.py (add any print statement)

![modify_app](./images/image-3.png)

### Rebuild and compare timing
![bad_rebuilt](./images/image-4.png)

In Dockerfile.bad, pip install runs again. Because COPY . . copies all project files before installing dependencies, changing app.py causes a cache miss at the COPY . . step. Since RUN pip install -r requirements.txt comes after it, Docker also has to rerun pip install.

![good_rebuilt](./images/image-5.png)

In Dockerfile.good, pip install does not run again. Because requirements.txt is copied separately before the rest of the code, Docker can reuse the cached dependency installation layer if only app.py changes.

Finally, `Dockerfile.bad` took **5.5s total** and reran `pip install` for **4.0s**, while `Dockerfile.good` took only **0.9s total** because the dependency installation step was cached.

### Answer: At which step does a cache miss occur in each case? Why?
In `Dockerfile.bad`, the cache miss occurs at `COPY . .` after `app.py` is changed; because `RUN pip install -r requirements.txt` comes after that step, Docker also reruns `pip install`.

In `Dockerfile.good`, the cache miss occurs only at `COPY . .`; because `COPY requirements.txt .` and `RUN pip install --no-cache-dir -r requirements.txt` happen before copying the app code, Docker reuses the cached dependency installation layer.

---

## Task 3: .dockerignore
### Check the build context size WITHOUT .dockerignore
![without_dockerignore](./images/image-6.png)

### Check the build context size WITH .dockerignore
![with_dockerignore](./images/image-7.png)

### Verify the secret is not in the image:
![not_in_image](./images/image-8.png)

### Answer: By how much did the build context size decrease?
Before `.dockerignore`, the build context size was 72.7 MB. After adding `.dockerignore`, the build context size became 5.12 kB.
So the build context decreased by 72.7 MB - 0.00512 MB = 72.69488 MB.

---

## Task 4: Multi-Stage Build
### 4.1 Single-stage Dockerfile

![single_stage](./images/image-9.png)

### 4.2 Multi-stage Dockerfile

![multi_stage](./images/image-10.png)

### Answer:
### 1. What is the size difference between the two images?
From my output:

```text
hw2-single:latest   458MB
hw2-multi:latest    90.6MB
```
The multi-stage image is smaller by 458MB - 90.6MB = **367.4MB** than the single-stage image.

### 2. Run both containers — do they produce the same output?
Yes, both containers produce the same output because both run the same pipeline.py script with the same pandas dependency.

![same_outputs](./images/image-11.png)

### 3. What exactly is copied with COPY --from=builder ?
Command: `COPY --from=builder /packages /usr/local/lib/python3.11/site-packages`

copies only the installed Python dependencies from the builder stage into the final runner stage.

In this task, the builder stage installs pandas and its dependencies into /packages. Then the runner stage copies that /packages directory into Python’s site-packages directory.

It does not copy the whole builder image. It only copies the selected dependency directory.

---

## Task 5: Build-Time Secrets
### 5.1 Bad approach — ARG
![bad_build](./images/image-12.png)
![bad_inspect](./images/image-13.png)

### Can you find supersecret123 in the output?
Yes, It appears in the image history in the ARG API_TOKEN=supersecret123 layer and also in the RUN command layer. This shows that using ARG for secrets is unsafe because the secret can be stored in Docker image metadata/history.

### 5.2 Good approach — BuildKit --secret
![good_build_inspect](./images/image-14.png)

### Answer:
### 1. What does docker history --no-trunc show for each image? Where is the token visible?
For the bad image, built with `ARG`, the command: `docker history --no-trunc hw2-secret-bad:latest | grep supersecret` shows supersecret123 in the image history. The token is visible in the build argument layer and in the RUN command layer. This means the secret became part of the image metadata/history, which is unsafe.

For the good image, built with BuildKit --secret, the command: `docker history --no-trunc hw2-secret-good:latest | grep supersecret` does not show supersecret123. The secret is not stored in the final image history. It is only mounted temporarily during the build step.

### 2. What is /run/secrets/api_token inside the container — a regular file or something else? Does it exist after the RUN command finishes?
During the build step, /run/secrets/api_token is a temporary secret file mounted by BuildKit. It can be read like a normal file during that specific RUN command, but it is not copied into the image layer. After the RUN command finishes, /run/secrets/api_token no longer exists. It also does not exist when the final container is started.

### 3. Why should you add token.txt to .dockerignore ?
token.txt should be added to .dockerignore because it contains a secret. If it is not ignored, Docker may send it to the build context. Then it could accidentally be copied into the image with a command like: `COPY . .`. Adding it to .dockerignore reduces the risk of leaking the secret into the image or build context.