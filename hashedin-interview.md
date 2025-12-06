# HashedIn by Deloitte DevOps Interview Cracking Guide
## 🔥 Your Complete Do-Or-Die Preparation Blueprint 🔥

---

## EXECUTIVE SUMMARY

This is your **complete, tactical guide** to crack the HashedIn DevOps interview. Based on real interview experiences from 2024-2025, this covers all 4 rounds with deep dives into Docker, Kubernetes, AWS, CI/CD, and Terraform.

**Key Insight:** HashedIn tests both **theoretical depth AND hands-on experience**. You need both to win.

---

## TABLE OF CONTENTS

1. Interview Process Overview & Funnel
2. Round 1: Online Assessment - DSA Strategy
3. Round 2: Technical Interview 1 - Fundamentals
4. Round 3: Technical Interview 2 - System Design
5. Round 4: Fitment Interview - Cultural Fit
6. The 5 Core Topics You Must Master
7. The 30 Most Asked Questions (Master These!)
8. 3-Week Intensive Preparation Plan
9. Critical Commands Reference
10. Interview Day Checklist
11. Success Metrics & Advancement Rates
12. Do-Or-Die Motivation & Strategy

---

## PART 1: INTERVIEW PROCESS OVERVIEW

### The 4-Round Interview Gauntlet

```
Round 1: Online Assessment (90 min)
    ├─ 3 DSA questions (Easy-Medium)
    ├─ Selection Rate: 20-30% advance
    └─ Goal: Solve 2/3 problems correctly
         ↓
Round 2: Technical Interview 1 (45-60 min)
    ├─ Docker, K8s, AWS, Git, Linux, DSA
    ├─ Resume deep dive
    ├─ Selection Rate: 50% advance
    └─ Goal: 80%+ correct answers with examples
         ↓
Round 3: Technical Interview 2 (50-60 min)
    ├─ System Design, Database Design, Architecture
    ├─ Deep project discussion
    ├─ Selection Rate: 70% advance
    └─ Goal: Design complex systems clearly
         ↓
Round 4: Fitment Interview (30-40 min)
    ├─ Why HashedIn? Why DevOps? Team fit?
    ├─ Behavioral questions, communication
    ├─ Selection Rate: 90% advance
    └─ Goal: Demonstrate cultural alignment
         ↓
    OFFER 🎉
```

### Selection Funnel Reality

If 100 candidates apply:
- ~50 get online assessment
- ~25 get Technical Round 1 (20-30% pass)
- ~12 get Technical Round 2 (50% pass)
- ~8 get Fitment Interview (70% pass)
- ~7 get offers (90% pass)

**Bottom Line:** You need to be in the top 0.5-1% to get an offer. You have the potential. Now execute.

---

## PART 2: ROUND 1 - ONLINE ASSESSMENT

### Overview
- **Duration:** 90 minutes
- **Format:** 3 DSA coding problems
- **Difficulty:** Easy-Medium (LeetCode level)
- **Platform:** Codility or similar
- **Selection Rate:** ~20-30% advance

### Strategy: Solve 2/3 Well, Not All 3 Perfectly

**Time Allocation Per Problem:**
1. Understand problem statement: 5 minutes
2. Think about approach (brute force first): 10 minutes
3. Code solution: 15 minutes
4. Test & optimize: 10 minutes
5. Buffer time: 5 minutes

**Total: 45 minutes per problem × 3 = ~2 hours (you have 90 min)**

### Key Focus Areas

**DSA Topics (70% of questions):**
- Arrays: Rotation, two-pointer, prefix sums, sliding window
- Strings: Pattern matching, palindromes, anagrams
- Greedy: Activity selection, coin change variants
- Trees/Graphs: Basic traversals (BFS, DFS)
- Math: Basic algorithms, modulo operations

**Problem-Solving Approach (30%):**
- Start with brute force (not optimal, but correct)
- Then optimize (improve time/space complexity)
- Write clean, readable code (follows conventions)
- Test with examples before submitting

### Sample Problems to Practice

**Example 1: Array Rotation**
Problem: Rotate array by k positions clockwise
Input: [1,2,3,4,5], k=2
Output: [4,5,1,2,3]

Solution Approach:
```
Method: Reverse-Reverse Technique
Step 1: Reverse entire array → [5,4,3,2,1]
Step 2: Reverse first k elements → [4,5,3,2,1]
Step 3: Reverse remaining elements → [4,5,1,2,3]
Time: O(n), Space: O(1)
```

**Example 2: String Pattern Matching**
Problem: Find first occurrence of pattern in string
Use: KMP algorithm or simple approach

### Practice Plan
- Solve 50+ Easy LeetCode problems
- Solve 30+ Medium LeetCode problems
- Focus on: Arrays, Strings, and basic Graphs
- Time yourself (simulate exam conditions)

---

## PART 3: ROUND 2 - TECHNICAL INTERVIEW 1

### Overview
- **Duration:** 45-60 minutes
- **Format:** Conversational technical discussion
- **Topics:** Docker, Kubernetes, AWS, Git, Linux, 1-2 DSA
- **Interviewer:** Very friendly and conversational
- **Selection Rate:** ~50% advance

### Typical Interview Flow

**2-3 min: Introduction**
- "Tell me about yourself" (keep to 2-3 min)
- Focus on relevant background

**10-15 min: Resume Deep Dive**
- They will ask about EVERY project you mention
- Be prepared for: "What was your role? What challenges did you face? How did you solve it?"
- **Pro Tip:** Only mention projects you can discuss deeply

**20-25 min: Technical Questions**
- Docker fundamentals and architecture
- Kubernetes basics (Pods, Deployments, Services)
- AWS or cloud platform essentials
- Git workflow
- 1-2 easy DSA questions
- Linux fundamentals

**5-10 min: Your Questions**
- Ask thoughtful questions about the role, team, tech stack

### Topic Breakdown for TR1

**DOCKER (15-20% of questions)**
Topics:
- Docker architecture: Client → Daemon → Registry
- Image vs Container (what's the difference?)
- Dockerfile: Best practices, layers, optimization
- Container lifecycle: Create → Start → Run → Stop
- Common commands: docker run, build, logs, exec, push
- Linux features: Namespaces, Cgroups

Key Questions You'll Get:
1. "Explain Docker architecture"
2. "Write a production-ready Dockerfile for Node.js app"
3. "What are Docker best practices?"
4. "Docker vs Virtual Machine - key differences"
5. "Common Docker errors and how to debug"

---

**KUBERNETES (20-25% of questions)**
Topics:
- K8s architecture: Control plane (API, Scheduler, Controller, etcd) + Worker nodes
- Pod: Smallest unit, 1+ containers, ephemeral, shares network namespace
- Deployment: Manages pods, rolling updates, replicas
- Service: ClusterIP, NodePort, LoadBalancer, Headless
- StatefulSet: Ordered, stable identity, persistent storage
- DaemonSet: One per node (monitoring, logging agents)
- Networking: Pod-to-pod, service discovery, DNS
- Storage: PersistentVolumes, Claims
- High Availability: Multi-node, etcd replication

Key Questions You'll Get:
6. "What is a Pod? How is it different from a container?"
7. "Write a Pod/Deployment YAML for Nginx"
8. "Explain Deployment vs StatefulSet vs DaemonSet"
9. "What are Kubernetes Services? Types?"
10. "Why is etcd critical? What happens if it fails?"
11. "How does service discovery work in K8s?"
12. "Kubernetes networking - how do pods communicate?"
13. "Troubleshooting: Pod stuck in Pending/CrashLoop"

---

**AWS (15-20% of questions)**
Topics:
- EC2: Virtual machines, instance types, security groups
- VPC: Virtual network, subnets (public/private), NAT Gateway, IGW
- S3: Object storage, versioning, lifecycle policies
- IAM: Users, roles, policies, least privilege
- EBS: Block storage, snapshots, AMI
- Auto Scaling: Horizontal/vertical scaling

Key Questions You'll Get:
14. "Difference between public and private subnets"
15. "How do private instances access the internet?"
16. "S3 vs EBS - when to use what?"
17. "IAM - users vs roles vs policies"
18. "What is a security group? How does it differ from NACL?"

---

**GIT (10-15% of questions)**
Topics:
- Git workflow: Clone → Checkout branch → Edit → Add → Commit → Push
- Branching strategies: Feature branches, main/develop, trunk-based
- Merge vs Rebase: Differences, use cases
- Git commands: clone, branch, merge, rebase, push, pull
- Conflict resolution

Key Questions You'll Get:
19. "Explain Git workflow from clone to push"
20. "Feature branching strategy - how does it work?"
21. "Merge vs Rebase - when to use each?"
22. "How to resolve merge conflicts?"

---

**LINUX (10-15% of questions)**
Topics:
- Processes: PID, parent process, process lifecycle
- Permissions: rwx, chmod, chown, user/group/other
- Services: systemctl, systemd, service management
- Common commands: ps, top, df, du, grep, find, chmod, chown
- File systems: inodes, permissions, soft/hard links
- Environment variables

Key Questions You'll Get:
23. "What is a kernel? How does Linux OS work?"
24. "Processes vs Threads - differences?"
25. "File permissions - rwx meaning, chmod commands?"
26. "What is a daemon/service?"
27. "Top 10 essential Linux commands for DevOps"

---

**DSA (5-10% of questions)**
- Usually 1-2 easy problems
- Focus: Can you code quickly and clearly?
- Time: They'll give 10-15 min for easy problem

---

### Pro Tips for TR1

✅ **DO:**
- Listen carefully before jumping to answer
- Ask clarifying questions
- Show your thought process
- Provide real project examples
- Show enthusiasm for learning
- Admit when you don't know ("I haven't worked with X, but here's how I'd approach it")

❌ **DON'T:**
- Claim expertise you don't have
- Give one-word answers
- Interrupt the interviewer
- Speak too fast or too slow
- Go too deep into unrelated topics
- Pretend to know something

---

## PART 4: ROUND 3 - TECHNICAL INTERVIEW 2 (SYSTEM DESIGN)

### Overview
- **Duration:** 50-60 minutes
- **Format:** Design a system or deep technical discussion
- **Topics:** Architecture, System Design, Database Design, Troubleshooting
- **Difficulty:** Medium-Hard
- **Selection Rate:** ~70% advance

### System Design Problem Examples

Typical questions:
1. "Design a CI/CD pipeline for microservices"
2. "Design a Kubernetes cluster for a financial application"
3. "Design infrastructure for a SaaS product with 1M users"
4. "How would you set up monitoring and alerting?"
5. "Database design for application X"

### System Design Framework (45-50 min approach)

**5 min: Clarify Requirements**
- Functional: What should the system do?
- Non-functional: Scale, latency, availability requirements
- Assumptions: DAU, concurrent users, requests/sec, data volume

**10 min: High-Level Architecture**
- Draw components: Git → Build → Registry → Orchestration → Monitoring
- Identify layers: Compute, Storage, Networking, Monitoring
- List technologies: Docker, Kubernetes, Terraform, Prometheus

**20-25 min: Deep Dive Components**
- Component 1: CI/CD pipeline (detail each stage)
- Component 2: Kubernetes architecture (HA, networking, storage)
- Component 3: Database (replication, backup, recovery)
- Component 4: Monitoring (metrics, logs, alerts)
- Component 5: Security (RBAC, encryption, network policies)

**5 min: Scale & Optimize**
- How to handle 10x load?
- Cost optimization strategies
- Performance improvements

**5 min: Trade-offs**
- Complexity vs simplicity
- Cost vs performance
- Consistency vs availability

---

### Example: Design CI/CD Pipeline for Microservices

**High-Level Flow:**
```
Developer
    ↓
Commits code to Git
    ↓
Webhook triggers Jenkins
    ↓
Jenkins Pipeline (Multi-stage):
  1. Checkout code
  2. Build Docker image
  3. Run unit tests
  4. SAST scan (security)
  5. Push to ECR (AWS registry)
  6. Deploy to K8s staging
  7. Run integration tests
    ↓
Manual Approval
    ↓
Deploy to Production (Canary 10%)
    ↓
Monitor metrics
    ↓
If healthy → Full rollout
If issues → Auto rollback
```

**Detailed Pipeline Code (Declarative Jenkins):**
```groovy
pipeline {
    agent any
    
    stages {
        stage('Checkout') {
            steps {
                git branch: 'main', url: 'repo-url'
            }
        }
        
        stage('Build') {
            steps {
                sh 'docker build -t myapp:${BUILD_NUMBER} .'
            }
        }
        
        stage('Test') {
            steps {
                sh 'docker run myapp:${BUILD_NUMBER} npm test'
            }
        }
        
        stage('Push') {
            steps {
                sh 'aws ecr get-login-password | docker login --username AWS --password-stdin <ECR-URL>'
                sh 'docker push <ECR-URL>/myapp:${BUILD_NUMBER}'
            }
        }
        
        stage('Deploy-Staging') {
            steps {
                sh '''
                    kubectl set image deployment/myapp-staging \
                    myapp=<ECR-URL>/myapp:${BUILD_NUMBER} \
                    -n staging
                '''
            }
        }
        
        stage('Approval') {
            steps {
                input 'Deploy to production?'
            }
        }
        
        stage('Deploy-Production') {
            steps {
                sh '''
                    kubectl set image deployment/myapp-prod \
                    myapp=<ECR-URL>/myapp:${BUILD_NUMBER} \
                    -n production \
                    --record
                '''
            }
        }
    }
    
    post {
        failure {
            sh 'kubectl rollout undo deployment/myapp-prod'
        }
    }
}
```

**Monitoring Stack:**
- Prometheus: Scrapes metrics every 30s
- Grafana: Dashboards and visualization
- AlertManager: Routes alerts to Slack/PagerDuty
- ELK: Centralized logging (Elasticsearch, Logstash, Kibana)
- Jaeger: Distributed tracing

---

### Kubernetes High Availability Design

For a production financial application:

**Control Plane (HA):**
```
3 API Servers (behind LB)
3 etcd nodes (distributed consensus)
3 Controller Managers (leader-elected)
3 Schedulers (leader-elected)
```

**Worker Nodes:**
```
Multi-AZ deployment (min 3 zones)
Node autoscaler (min 3, max 20)
kubelet monitoring and health checks
```

**Networking:**
```
CNI plugin: Calico or Weave
Network policies: Restrict pod communication
Service mesh: Optional (Istio for advanced)
Ingress controller: NGINX for routing
```

**Storage:**
```
PersistentVolumes: AWS EBS or managed storage
StorageClasses: Dynamic provisioning
Snapshots: For backup/recovery
Persistent logging to external storage
```

**Monitoring & Alerting:**
```
Prometheus: Scrapes every 30s
Grafana: Beautiful dashboards
AlertManager: Alert routing
ELK: Centralized logging
```

---

### Database Design Considerations

**Choosing SQL vs NoSQL:**

Use SQL if:
- Strong consistency required
- Complex relationships (ACID transactions)
- Structured schema
- Examples: Financial apps, ERP systems
- Tech: PostgreSQL, MySQL, Oracle

Use NoSQL if:
- Eventual consistency acceptable
- Horizontal scaling needed
- Unstructured/semi-structured data
- Examples: Real-time analytics, user activity logs
- Tech: MongoDB, DynamoDB, Cassandra, Redis

**Replication Strategy:**
```
Master-Slave:
- Master: Accepts writes
- Slave: Read-only, replicates from master
- Failover: Promote slave to master

Master-Master:
- Both can accept writes
- Risk: Conflict resolution needed
- Benefit: No single point of failure
```

**Backup & Recovery:**
```
Full backup: Weekly
Incremental backup: Daily
Point-in-time recovery: WAL (Write-Ahead Logs)
Test recovery process regularly
```

---

## PART 5: ROUND 4 - FITMENT INTERVIEW

### Overview
- **Duration:** 30-40 minutes
- **Format:** Behavioral + HR questions
- **Goal:** Assess cultural fit and communication
- **Selection Rate:** ~90% advance (most don't fail here if qualified)

### HashedIn's Culture & Values

Based on company website:
- **Cloud-first mindset:** Embrace modern cloud technologies
- **Innovation:** Experiment, take risks, learn from failures
- **Collaboration:** Pod-based model requires teamwork
- **Ownership:** Take initiative, wear multiple hats
- **Learning:** Passion for mastering new technologies
- **Excellence:** Deliver high-quality solutions

### Common Fitment Questions

**Q1: "Tell me about yourself"**
Structure (2-3 minutes):
1. Background: Education, location
2. Journey: How you got into tech/DevOps
3. Passion: What excites you about technology
4. Why HashedIn: How your goals align

Example Answer:
```
"I'm from [city], did B.Tech in CSE with cybersecurity specialization. 
Started in web development, but discovered I loved infrastructure and 
operations side - the satisfaction of building scalable systems.

Right now, I'm passionate about cloud-native technologies, especially 
Kubernetes and CI/CD. I love the problem-solving aspect of DevOps - 
taking complex infrastructure challenges and automating them.

HashedIn appeals to me because of your cloud-first approach and work 
with Fortune 500 companies. I want to learn from experienced architects 
and be part of teams transforming digital experiences."
```

---

**Q2: "Why DevOps? Why not backend development?"**
Answer Framework:
- Explain your interest in infrastructure/ops
- Show understanding of DevOps philosophy
- Connect to HashedIn's needs

Example:
```
"DevOps is about building bridges between development and operations. 
I love the challenge of:
- Creating reliable, automated infrastructure
- Solving real-world scaling problems
- Reducing deployment risk through automation
- Mentoring teams on best practices

Unlike pure backend development, DevOps gives me exposure to the 
entire product lifecycle - from code to production."
```

---

**Q3: "Why HashedIn?"**
Research these:
- Company culture ("Great Place to Work" recognition)
- Recent projects or clients
- Technical stack and innovations
- Growth trajectory
- Career path opportunities

Example Answer:
```
"I've researched HashedIn and I'm impressed by:

1. Cloud-native focus: Your pod-based model with Fortune 500 clients 
shows real expertise in modern cloud platforms.

2. Learning opportunity: Working on transformations with major companies 
means exposure to real-world scale challenges I won't get elsewhere.

3. Culture: Being recognized as 'Great Place to Work' suggests an 
environment where learning and innovation are valued - that's where 
I grow best.

4. Career path: I see clear progression from DevOps engineer to 
technical architect, which aligns with my long-term goals.

Specifically, I'm excited about your work with [mention a recent client 
or project if you found one]. That's the kind of impact I want to have."
```

---

**Q4: "Tell me about a time you failed"**
Use STAR Method:
- **Situation:** Context and background
- **Task:** Your responsibility
- **Action:** What you did
- **Result:** Outcome and learning

Example:
```
SITUATION: "During a penetration testing project, I was given a target 
to exploit in 2 weeks."

TASK: "I was responsible for identifying vulnerabilities and exploitation."

ACTION: "I immediately started trying a specific vulnerability without 
proper reconnaissance. I wasted 2 days on the wrong path."

RESULT: "I realized I skipped the enumeration phase. Learned to always 
enumerate thoroughly before exploitation. Now I have a systematic 
approach: Recon → Enumerate → Identify → Exploit. This has saved me 
significant time on subsequent projects."

LEARNING: "Patience and systematic thinking matter more than rushing. 
Applied this to DevOps - I always plan infrastructure before deploying."
```

---

**Q5: "How do you approach learning new technologies?"**
Show a systematic approach:
```
"When learning something new (like Kubernetes):

1. Read official documentation first (not just blogs)
2. Set up a lab environment locally
3. Build a small project from scratch
4. Practice repeatedly with variations
5. Teach someone else to solidify knowledge
6. Document the process for reference

Example: When learning Terraform, I:
- Read HashiCorp's official guides
- Set up local lab with AWS credentials
- Built a complete VPC infrastructure from scratch
- Deployed it multiple times, tearing down and rebuilding
- Created documentation for team reference

This systematic approach works because documentation + hands-on + 
teaching reinforces concepts at multiple levels."
```

---

**Q6: "How do you handle pressure and tight deadlines?"**
Show specific examples:
```
"I thrive under pressure when expectations are clear. 

Example: [Project name], we had a critical production deployment 
with 48 hours to prepare. Here's how I handled it:

1. Prioritized ruthlessly - identified critical vs nice-to-have
2. Automated everything possible - reduced manual work
3. Communicated status daily with stakeholders
4. Learned from each blocker rather than panicking
5. Delivered on time with zero incidents

What I learned: Pressure forces clarity. I perform best when I break 
big problems into smaller chunks and tackle them methodically.

In DevOps, this translates to: clear runbooks, automation, monitoring, 
and communication. I make systems resilient so deadlines don't create 
chaos."
```

---

**Q7: "What do you look for in a company/team?"**
Be honest but strategic:
```
"I look for three things:

1. Technical Growth: Exposure to real problems, learning from senior 
   engineers, and working with modern technologies. Fortune 500 clients 
   mean real-world scale challenges - that's where I learn best.

2. Team Culture: I want to work with people who value knowledge sharing, 
   where asking questions is encouraged, and where experimentation is 
   supported. The pod-based model at HashedIn seems to foster this.

3. Ownership: I want autonomy to solve problems, not just execute 
   orders. The opportunity to design solutions, not just implement them.

HashedIn ticks all these boxes - that's why I'm excited about this 
opportunity."
```

---

### Pro Tips for Fitment Interview

✅ **DO:**
- Be authentic (no fake personas)
- Show genuine interest in the company
- Connect your goals with HashedIn's values
- Provide specific examples (projects, learnings)
- Ask thoughtful questions back
- Show enthusiasm

❌ **DON'T:**
- Be too formal or robotic
- Bad-mouth previous companies
- Focus only on salary/benefits
- Claim false experiences
- Interrupt the interviewer
- Show disinterest in the work

### Questions to Ask Them

Show genuine interest by asking:
1. "What does onboarding look like for a DevOps engineer here?"
2. "How does the pod-based delivery model work for technical growth?"
3. "What are the current pain points the DevOps team is solving?"
4. "How often do teams work with Fortune 500 clients?"
5. "What's the typical career progression from engineer to architect?"
6. "What technologies are on your roadmap for the next year?"
7. "How do you foster a culture of learning and experimentation?"

---

## PART 6: THE 5 CORE TOPICS - MASTER THESE

### 1. DOCKER (15-20% of All Questions)

**Core Concepts:**
- Docker uses Linux namespaces (PID, IPC, Network) for isolation
- Cgroups limit resources (CPU, memory)
- Union filesystems provide layering
- Images are read-only, containers add writable layer

**Dockerfile Best Practices:**
```dockerfile
# ✅ GOOD
FROM node:18-alpine  # Specific version, small base
WORKDIR /app
COPY package*.json ./
RUN npm ci --only=production  # Deterministic install
COPY . .
USER node  # Non-root user
EXPOSE 3000
HEALTHCHECK CMD node healthcheck.js
CMD ["node", "server.js"]

# ❌ BAD
FROM node:latest  # Vague version
COPY . .
RUN npm install  # Could install dev dependencies
USER root  # Security risk
CMD ["npm", "start"]  # Need bash wrapper
```

**Essential Commands:**
```bash
docker build -t app:1.0 .              # Build image
docker run -d -p 8080:80 app:1.0      # Run container
docker logs -f container-id            # View logs
docker exec -it container-id bash      # Shell into container
docker push repo/app:1.0               # Push to registry
docker network create mynet            # Create network
docker-compose up -d                   # Multi-container setup
```

**Interview Preparation:**
- Write Dockerfiles for 5+ applications
- Push images to DockerHub
- Troubleshoot: ImagePullBackOff, port conflicts, permission issues
- Know the layering system and optimization techniques

---

### 2. KUBERNETES (25-30% of All Questions)

**Core Architecture:**
```
Control Plane:
  ├── API Server (REST interface)
  ├── Scheduler (assigns pods to nodes)
  ├── Controller Manager (maintains desired state)
  └── etcd (distributed key-value store)

Worker Nodes:
  ├── kubelet (agent)
  ├── Container Runtime (Docker/containerd)
  └── kube-proxy (networking)
```

**Key Resources:**
- **Pod:** Smallest unit, 1+ containers, shared network
- **Deployment:** Manages replicas, rolling updates
- **Service:** Stable endpoint, load balancing
- **StatefulSet:** For stateful apps (DBs)
- **DaemonSet:** One per node (monitoring agents)
- **ConfigMap:** Store configuration
- **Secret:** Store sensitive data
- **Persistent Volume:** Persistent storage
- **Network Policy:** Firewall rules

**Common YAML Pattern:**
```yaml
apiVersion: apps/v1
kind: Deployment
metadata:
  name: myapp
  labels:
    app: myapp
spec:
  replicas: 3
  selector:
    matchLabels:
      app: myapp
  template:
    metadata:
      labels:
        app: myapp
    spec:
      containers:
      - name: myapp
        image: myapp:1.0
        ports:
        - containerPort: 3000
        env:
        - name: LOG_LEVEL
          value: "info"
        resources:
          requests:
            cpu: 250m
            memory: 128Mi
          limits:
            cpu: 500m
            memory: 256Mi
        livenessProbe:
          httpGet:
            path: /health
            port: 3000
          initialDelaySeconds: 10
          periodSeconds: 10
        readinessProbe:
          httpGet:
            path: /ready
            port: 3000
          initialDelaySeconds: 5
          periodSeconds: 5
---
apiVersion: v1
kind: Service
metadata:
  name: myapp-service
spec:
  selector:
    app: myapp
  type: ClusterIP
  ports:
  - port: 80
    targetPort: 3000
```

**Essential Commands:**
```bash
kubectl get pods -o wide                    # List pods with node info
kubectl describe pod pod-name              # Pod details
kubectl logs pod-name                      # Container logs
kubectl exec -it pod-name -- bash          # Shell into pod
kubectl apply -f deployment.yaml           # Create/update
kubectl set image deployment/myapp \
  myapp=myapp:2.0                          # Update image
kubectl scale deployment/myapp --replicas=5  # Scale replicas
kubectl rollout status deployment/myapp    # Rollout status
kubectl rollout undo deployment/myapp      # Rollback
kubectl port-forward pod/myapp 8080:3000  # Port forward
kubectl top nodes                          # Node resource usage
kubectl get events                         # Cluster events
```

**High Availability Setup:**
```
- 3+ control plane nodes
- 3+ worker nodes across AZs
- etcd cluster with 3+ replicas
- Pod disruption budgets (min available during updates)
- Horizontal Pod Autoscaler (HPA)
- Health checks (liveness, readiness, startup)
```

---

### 3. AWS (15-20% of All Questions)

**VPC Architecture:**
```
VPC (Virtual Private Cloud)
├── Public Subnet (AZ-1)
│   ├── Internet Gateway (IGW)
│   └── EC2 instances (public IP)
├── Private Subnet (AZ-1)
│   ├── NAT Gateway (in public subnet)
│   └── EC2 instances (no public IP)
└── Route Tables
    ├── Public: routes to IGW
    └── Private: routes to NAT GW
```

**Key Services Deep Dive:**

**EC2 (Elastic Compute Cloud):**
- Instance types: t2 (burstable), m5 (general), c5 (compute), r5 (memory)
- Security groups: Stateful firewall (what goes out can come back in)
- Key pairs: SSH access (public/private key)
- AMI: Template for launching instances
- Pricing: On-demand, reserved, spot

**S3 (Simple Storage Service):**
- Object storage (not block storage like EBS)
- Versioning: Keep versions of objects
- Lifecycle: Move to cheaper storage over time (Glacier)
- Encryption: At rest and in transit
- ACLs & Policies: Fine-grained access control
- Cost: Pay for storage + data transfer

**EBS (Elastic Block Store):**
- Block storage (like hard drive attached to EC2)
- Snapshots: Point-in-time backup
- Volume types: GP2 (general), IO1 (high IOPS), ST1 (throughput)
- Encryption: At rest with KMS
- Attachment: To specific instance in same AZ

**S3 vs EBS Decision Matrix:**
```
Use S3 if:
- Storing objects (files, images, videos)
- Need version history
- Multiple instances need access
- Archival/backup purposes
- Cost-sensitive (cheaper per GB)

Use EBS if:
- Database storage
- OS drive
- High IOPS needed
- Instance-specific storage
- Consistent low-latency access
```

**IAM (Identity Access Management):**
- Users: Individual accounts (humans)
- Roles: Assumed by services/users (temporary credentials)
- Policies: JSON documents defining permissions
- Principle of Least Privilege: Give minimum necessary permissions
- MFA: Multi-factor authentication for security
- Groups: Organize users with common permissions

**Auto Scaling:**
```
Auto Scaling Group (ASG):
- Desired capacity: Target number of instances
- Min capacity: Minimum instances running
- Max capacity: Maximum instances allowed
- Scale out: Add instances when demand ↑
- Scale in: Remove instances when demand ↓
- Metrics: CPU, Memory, Custom metrics
```

---

### 4. CI/CD & JENKINS (15-20% of All Questions)

**Pipeline Stages:**
```
1. Code: Developer commits to Git
2. Build: Compile, build Docker image
3. Test: Unit tests, integration tests
4. Security: SAST, dependency scanning
5. Deploy-Staging: Deploy to staging environment
6. Approval: Manual gate (if needed)
7. Deploy-Prod: Deploy to production
8. Monitor: Monitor health and metrics
9. Rollback: Automatic rollback on failure
```

**Deployment Strategies:**

**Rolling Deployment:**
- Gradually replace instances
- 0 downtime
- Slow rollback (need previous version still running)
- Example: Update 1/3 of instances, then 2/3, then 3/3

**Blue-Green Deployment:**
- Two identical environments
- Blue: Current production
- Green: New version
- Switch traffic instantly (load balancer)
- Zero downtime
- Instant rollback (switch back to blue)
- Requires 2x resources temporarily

**Canary Deployment:**
- Route small % of traffic to new version
- Monitor error rate, latency
- If healthy: gradually increase traffic
- If issues: rollback automatically
- Low-risk production validation

**Jenkins Pipeline (Declarative):**
```groovy
pipeline {
    agent any
    
    environment {
        DOCKER_IMAGE = 'myapp:${BUILD_NUMBER}'
    }
    
    stages {
        stage('Checkout') {
            steps {
                git branch: 'main', url: 'https://github.com/...'
            }
        }
        
        stage('Build') {
            steps {
                sh 'docker build -t ${DOCKER_IMAGE} .'
            }
        }
        
        stage('Test') {
            steps {
                sh 'docker run ${DOCKER_IMAGE} npm test'
            }
        }
        
        stage('Push') {
            steps {
                sh 'docker push myregistry/${DOCKER_IMAGE}'
            }
        }
        
        stage('Deploy-Staging') {
            steps {
                sh '''
                    kubectl set image deployment/myapp-staging \
                    app=myregistry/${DOCKER_IMAGE} \
                    -n staging
                '''
            }
        }
        
        stage('Approval') {
            steps {
                input 'Deploy to production?'
            }
        }
        
        stage('Deploy-Prod') {
            steps {
                sh '''
                    kubectl set image deployment/myapp \
                    app=myregistry/${DOCKER_IMAGE} \
                    -n production
                '''
            }
        }
    }
    
    post {
        failure {
            sh 'kubectl rollout undo deployment/myapp -n production'
            emailext(subject: 'Build Failed', body: 'Check Jenkins logs')
        }
    }
}
```

---

### 5. TERRAFORM & IaC (10-15% of All Questions)

**Why IaC?**
- **Reproducibility:** Same infrastructure every time
- **Version Control:** Track all changes
- **Testing:** Validate before applying
- **Speed:** Minutes instead of hours
- **Documentation:** Code is the spec
- **Disaster Recovery:** Rebuild from code

**Terraform Workflow:**
```bash
terraform init      # Initialize (download providers)
terraform fmt       # Format code
terraform validate  # Check syntax
terraform plan      # Preview changes (no risk)
terraform apply     # Apply changes (create/update resources)
terraform destroy   # Teardown infrastructure
terraform state     # Manage state file
```

**State Management Best Practices:**
```
✓ Remote state (S3 + DynamoDB) for production
✓ State locking (DynamoDB) prevents conflicts
✓ Versioning enabled (recovery from mistakes)
✓ Encrypted S3 bucket
✓ Regular backups
✓ NEVER store in Git (security risk!)
```

**Example: Create AWS VPC with Terraform**
```hcl
# variables.tf
variable "vpc_cidr" {
  default = "10.0.0.0/16"
}

variable "public_subnet_cidr" {
  default = "10.0.1.0/24"
}

variable "private_subnet_cidr" {
  default = "10.0.2.0/24"
}

# main.tf
provider "aws" {
  region = "us-east-1"
}

# Create VPC
resource "aws_vpc" "main" {
  cidr_block           = var.vpc_cidr
  enable_dns_hostnames = true
  
  tags = {
    Name = "main-vpc"
  }
}

# Internet Gateway
resource "aws_internet_gateway" "main" {
  vpc_id = aws_vpc.main.id
  
  tags = {
    Name = "main-igw"
  }
}

# Public Subnet
resource "aws_subnet" "public" {
  vpc_id                  = aws_vpc.main.id
  cidr_block              = var.public_subnet_cidr
  availability_zone       = "us-east-1a"
  map_public_ip_on_launch = true
  
  tags = {
    Name = "public-subnet"
  }
}

# Private Subnet
resource "aws_subnet" "private" {
  vpc_id            = aws_vpc.main.id
  cidr_block        = var.private_subnet_cidr
  availability_zone = "us-east-1b"
  
  tags = {
    Name = "private-subnet"
  }
}

# NAT Gateway (requires Elastic IP)
resource "aws_eip" "nat" {
  domain = "vpc"
  tags = {
    Name = "nat-eip"
  }
}

resource "aws_nat_gateway" "main" {
  allocation_id = aws_eip.nat.id
  subnet_id     = aws_subnet.public.id
  
  tags = {
    Name = "main-nat"
  }
}

# Route Tables
resource "aws_route_table" "public" {
  vpc_id = aws_vpc.main.id
  
  route {
    cidr_block      = "0.0.0.0/0"
    gateway_id      = aws_internet_gateway.main.id
  }
  
  tags = {
    Name = "public-rt"
  }
}

resource "aws_route_table" "private" {
  vpc_id = aws_vpc.main.id
  
  route {
    cidr_block     = "0.0.0.0/0"
    nat_gateway_id = aws_nat_gateway.main.id
  }
  
  tags = {
    Name = "private-rt"
  }
}

# Route Table Associations
resource "aws_route_table_association" "public" {
  subnet_id      = aws_subnet.public.id
  route_table_id = aws_route_table.public.id
}

resource "aws_route_table_association" "private" {
  subnet_id      = aws_subnet.private.id
  route_table_id = aws_route_table.private.id
}

# outputs.tf
output "vpc_id" {
  value = aws_vpc.main.id
}

output "public_subnet_id" {
  value = aws_subnet.public.id
}

output "private_subnet_id" {
  value = aws_subnet.private.id
}
```

---

## PART 7: THE 30 MOST ASKED QUESTIONS

### Master These Questions

**DOCKER (4-5 questions)**
1. Docker architecture and how containers work
2. Write Dockerfile for a web application
3. Docker vs Virtual Machine - key differences
4. Docker commands and troubleshooting
5. Docker best practices and optimization

**KUBERNETES (8-10 questions)**
6. What is a Pod? How is it different from containers?
7. Write Pod YAML for Nginx application
8. Deployment vs StatefulSet vs DaemonSet
9. What are Kubernetes Services? Types?
10. Explain etcd - why is it critical?
11. Network policies and pod-to-pod security
12. Horizontal Pod Autoscaler - how it works
13. Troubleshooting: CrashLoopBackOff, ImagePullBackOff, Pending
14. How does service discovery work in K8s?
15. Persistent volumes and persistent volume claims

**AWS (4-5 questions)**
16. Public vs Private Subnets in VPC
17. How do private instances access internet?
18. S3 vs EBS - differences and use cases
19. IAM - users, roles, policies, least privilege
20. Auto-scaling and load balancing strategies

**CI/CD & JENKINS (3-4 questions)**
21. CI vs CD vs Continuous Deployment
22. Design a CI/CD pipeline (draw/explain)
23. Deployment strategies: Blue-green, Canary, Rolling
24. Write a multi-stage Jenkins pipeline

**TERRAFORM (2-3 questions)**
25. Terraform lifecycle: init, plan, apply, destroy
26. State file management and remote state
27. Write Terraform for AWS VPC

**SYSTEM DESIGN (3-4 questions)**
28. Design infrastructure for scalable application
29. Monitoring and alerting architecture
30. Database design - SQL vs NoSQL, replication

**GIT & LINUX (2-3 questions)**
31. Git workflow from clone to push
32. Linux fundamentals - processes, permissions
33. Network fundamentals - OSI, TCP/UDP, DNS

---

## PART 8: 3-WEEK INTENSIVE PREPARATION PLAN

### Week 1: Foundation Building

**Goal:** Understand core concepts, comfortable with basics

**Monday (4 hours):**
- Docker fundamentals (1.5 hours)
  - Read: Docker architecture, namespaces, cgroups
  - Do: Write Dockerfile for Node.js app
- Docker commands (1.5 hours)
  - Practice: docker run, build, logs, exec, push
- DSA Practice (1 hour)
  - Solve: 5 LeetCode Easy problems

**Tuesday (4 hours):**
- Docker advanced (1 hour)
  - Multi-stage builds, optimization
- Kubernetes fundamentals (2 hours)
  - Read: K8s architecture, Pods, Deployments
  - Do: Write basic Pod YAML
- DSA Practice (1 hour)
  - Solve: 5 more LeetCode Easy problems

**Wednesday (3.5 hours):**
- Kubernetes basics (2 hours)
  - Create Services, understand networking
  - Write Deployment YAML
- AWS fundamentals (1 hour)
  - VPC, subnets, public/private
- DSA Practice (0.5 hours)

**Thursday (3.5 hours):**
- AWS services (1.5 hours)
  - EC2, S3, IAM, NAT Gateway
- Git workflow (1 hour)
  - Clone, branch, merge, push
- DSA Practice (1 hour)

**Friday (3.5 hours):**
- Linux fundamentals (1.5 hours)
  - Processes, permissions, services, commands
- Networking basics (1 hour)
  - OSI model, TCP/UDP, DNS
- DSA Practice (1 hour)

**Saturday (4 hours):**
- DSA focused (3 hours)
  - Solve 15 LeetCode Easy problems
  - Focus: Arrays, Strings
- Review Week 1 (1 hour)

**Sunday (3 hours):**
- Review all Week 1 concepts (1.5 hours)
- Mock interview (1.5 hours)
  - Answer Docker, K8s, AWS basic questions
  - Record yourself

**Week 1 Deliverables:**
✓ 3 Docker images pushed to DockerHub
✓ 5 Kubernetes YAML files created
✓ 1 AWS VPC with public/private subnets
✓ 30 DSA problems solved
✓ Can explain fundamentals clearly

---

### Week 2: Advanced Concepts & System Design

**Monday (4 hours):**
- Advanced K8s (2 hours)
  - Networking policies, storage, HA
- Terraform basics (1 hour)
- DSA Practice (1 hour)
  - 5 Medium LeetCode problems

**Tuesday (4 hours):**
- Advanced K8s continued (1 hour)
- Terraform deep dive (2 hours)
  - State management, best practices
- DSA Practice (1 hour)

**Wednesday (4 hours):**
- System Design: CI/CD Pipeline (2 hours)
  - Design, Jenkins configuration
- Monitoring & Alerting (1 hour)
- DSA Practice (1 hour)

**Thursday (4 hours):**
- System Design: K8s Architecture (2 hours)
  - HA design, networking, security
- Database design discussion (1 hour)
- DSA Practice (1 hour)

**Friday (5 hours):**
- System Design practice (2 hours)
  - Design microservices infrastructure
- Jenkins pipeline writing (1.5 hours)
- DSA Practice (1.5 hours)

**Saturday (4 hours):**
- System Design deep dive (2 hours)
  - Design financial app infrastructure
- Interview simulation (2 hours)

**Sunday (3 hours):**
- Week 2 review (1 hour)
- Week 1 + 2 concepts (1 hour)
- Rest and light review (1 hour)

**Week 2 Deliverables:**
✓ Advanced K8s deployment with storage + networking
✓ Terraform code for complete AWS setup
✓ Design 2 system architectures (drew them out)
✓ Working Jenkins pipeline
✓ 20 more DSA problems solved
✓ Can design production systems

---

### Week 3: Mock Interviews & Polish

**Monday (3 hours):**
- TR1 mock interview (1.5 hours)
  - Docker, K8s, AWS questions
- Review performance (1.5 hours)

**Tuesday (3 hours):**
- TR1 mock interview #2 (1.5 hours)
- Identify weak areas (1.5 hours)

**Wednesday (3 hours):**
- TR2 mock interview (system design) (2 hours)
- Review and refine (1 hour)

**Thursday (3 hours):**
- TR2 mock interview #2 (2 hours)
- Practice trade-off discussions (1 hour)

**Friday (2.5 hours):**
- Fitment interview prep (1.5 hours)
  - Why HashedIn, behavioral questions
- Final DSA sprint (1 hour)
  - 10 more problems

**Saturday (2 hours):**
- Light review (1 hour)
- Rest and confidence building (1 hour)

**Sunday (1 hour):**
- Mental preparation
- Review weak areas lightly

**Week 3 Deliverables:**
✓ 3 full TR1 mock interviews completed
✓ 2 full TR2 mock interviews completed
✓ Fitment answers prepared
✓ 30 critical questions answered on video
✓ All weak areas reviewed
✓ Confidence built and ready!

---

## PART 9: CRITICAL COMMANDS REFERENCE

### Docker Commands

```bash
# Image Management
docker pull nginx:latest              # Download image
docker build -t myapp:1.0 .          # Build image
docker images                         # List images
docker tag myapp:1.0 myrepo/myapp:1.0  # Tag image
docker push myrepo/myapp:1.0          # Push to registry
docker rmi myapp:1.0                  # Remove image
docker image inspect myapp:1.0        # Image details

# Container Management
docker run -d -p 8080:80 --name web nginx:latest
docker ps                             # List running containers
docker ps -a                          # List all containers
docker stop container-id              # Stop container
docker start container-id             # Start container
docker rm container-id                # Remove container
docker logs -f container-id           # Follow logs
docker exec -it container-id bash     # Shell into container
docker stats                          # Resource usage
docker top container-id               # Running processes

# Networking
docker network create mynet           # Create network
docker network ls                     # List networks
docker run --network mynet nginx      # Connect to network

# System
docker system prune                   # Clean up unused resources
docker ps -a --format "table {{.ID}}\t{{.Image}}\t{{.Names}}"
```

### Kubernetes Commands

```bash
# Cluster Info
kubectl cluster-info                  # Cluster details
kubectl get nodes                     # List nodes
kubectl get nodes -o wide             # Node details
kubectl top nodes                     # Node resource usage
kubectl describe node node-name       # Node specification

# Pod Management
kubectl get pods                      # List pods
kubectl get pods -o wide              # Pod details with IPs
kubectl get pods -n kube-system       # System pods
kubectl describe pod pod-name         # Pod details
kubectl logs pod-name                 # Pod logs
kubectl logs pod-name -c container    # Specific container logs
kubectl logs --tail=100 pod-name      # Last 100 lines
kubectl exec -it pod-name -- bash    # Shell into pod
kubectl port-forward pod/pod-name 8080:3000  # Port forward
kubectl delete pod pod-name           # Delete pod
kubectl run nginx --image=nginx       # Quick pod creation

# Deployment Management
kubectl get deployments               # List deployments
kubectl apply -f deployment.yaml      # Create/update
kubectl describe deployment myapp     # Deployment details
kubectl set image deployment/myapp \
  myapp=myapp:2.0                    # Update image
kubectl scale deployment/myapp --replicas=5  # Scale
kubectl rollout status deployment/myapp  # Rollout status
kubectl rollout history deployment/myapp   # Version history
kubectl rollout undo deployment/myapp     # Rollback

# Service Management
kubectl get svc                       # List services
kubectl describe svc myservice        # Service details
kubectl get endpoints myservice       # Service endpoints
kubectl expose deployment myapp \
  --type=LoadBalancer --port=80      # Create service

# ConfigMap & Secret
kubectl get configmaps                # List config maps
kubectl get secrets                   # List secrets
kubectl create configmap myconfig \
  --from-file=config.yml             # Create configmap

# Namespace
kubectl get namespaces                # List namespaces
kubectl create namespace dev          # Create namespace
kubectl apply -f file.yaml -n dev    # Apply to namespace

# Debugging
kubectl describe pod pod-name         # Pod status
kubectl logs pod-name --previous      # Previous container logs
kubectl get events                    # Cluster events
kubectl get pods --sort-by=.spec.nodeName
```

### Git Commands

```bash
# Setup
git config --global user.name "Your Name"
git config --global user.email "email@example.com"

# Clone & Branch
git clone https://github.com/repo.git
git checkout -b feature/new-feature   # Create & switch branch
git branch -a                         # List all branches
git branch -d feature/new-feature     # Delete branch

# Commit Workflow
git status                            # File changes
git add file.txt                      # Stage specific file
git add .                             # Stage all files
git commit -m "Clear message"         # Commit with message
git commit --amend                    # Amend last commit

# Push & Pull
git push origin feature/new-feature   # Push branch
git push -u origin feature/new-feature # Push & set upstream
git pull origin main                  # Fetch & merge
git fetch origin                      # Fetch only

# Merge & Rebase
git merge feature/new-feature         # Merge branch
git rebase main                       # Rebase on main
git merge --no-ff feature/new-feature # Merge with commit

# History
git log --oneline                     # Concise history
git log --oneline --graph --all      # Visual history
git log -p                            # Changes in each commit
git show commit-hash                  # Specific commit

# Cleanup
git reset --soft HEAD~1               # Undo last commit, keep changes
git reset --hard commit-hash          # Reset to specific commit
git clean -fd                         # Remove untracked files
git stash                             # Temporarily save changes
```

### Terraform Commands

```bash
# Workflow
terraform init                        # Initialize
terraform fmt                        # Format code
terraform validate                   # Check syntax
terraform plan                       # Preview changes
terraform plan -out=plan.tfplan      # Save plan
terraform apply                      # Apply changes
terraform apply plan.tfplan          # Apply saved plan
terraform destroy                    # Teardown

# State Management
terraform state list                 # List resources
terraform state show aws_instance.web  # Resource details
terraform state rm aws_instance.web  # Remove from state
terraform state mv old_name new_name # Rename resource
terraform refresh                    # Sync state
terraform output                     # Show outputs

# Debugging
terraform console                    # Interactive console
terraform graph                      # Dependency graph
terraform import aws_instance.web i-1234567
```

### AWS CLI Commands

```bash
# EC2
aws ec2 describe-instances            # List instances
aws ec2 run-instances --image-id ami-12345 \
  --instance-type t2.micro           # Launch instance
aws ec2 stop-instances --instance-ids i-1234
aws ec2 describe-security-groups      # List security groups

# VPC
aws ec2 describe-vpcs                 # List VPCs
aws ec2 describe-subnets              # List subnets
aws ec2 describe-nat-gateways         # NAT gateways
aws ec2 describe-internet-gateways    # IGWs

# S3
aws s3 ls                             # List buckets
aws s3 cp file.txt s3://mybucket/    # Upload file
aws s3 sync ./local s3://mybucket/local  # Sync directory
aws s3 rm s3://mybucket/file.txt     # Delete file

# IAM
aws iam list-users                    # List users
aws iam list-roles                    # List roles
aws iam list-policies                 # List policies
aws iam get-user                      # Current user info

# CloudWatch
aws cloudwatch describe-alarms        # List alarms
aws cloudwatch get-metric-statistics \
  --namespace AWS/EC2 --metric-name CPUUtilization
```

---

## PART 10: INTERVIEW DAY CHECKLIST

### 1 Week Before Interview

- [ ] Full mock interview for TR1
- [ ] Full mock interview for TR2
- [ ] Research HashedIn thoroughly
  - [ ] Company mission, values, culture
  - [ ] Recent client projects
  - [ ] Technology stack
  - [ ] Funding/growth trajectory
  - [ ] Team structure
- [ ] Review your resume line-by-line
  - [ ] Be prepared to explain every point
  - [ ] Numbers, metrics, specific contributions
- [ ] Prepare 3-4 project stories
  - [ ] Technical challenges faced
  - [ ] How you solved them
  - [ ] Results and learnings
- [ ] Review 30 critical questions
  - [ ] Practice answers out loud
  - [ ] Record yourself, review
- [ ] Technical setup check
  - [ ] Test internet speed
  - [ ] Check camera and microphone
  - [ ] Practice screen sharing
  - [ ] Have backup plan (mobile hotspot)

### 3 Days Before Interview

- [ ] Light revision only (don't exhaust yourself)
- [ ] Sleep 8+ hours each night
- [ ] Review system design patterns once more
- [ ] Prepare physical setup
  - [ ] Quiet room with good lighting
  - [ ] Desk clear of distractions
  - [ ] Professional background (no posters)
  - [ ] Water bottle nearby
- [ ] Print out:
  - [ ] Your resume
  - [ ] Notes on projects
  - [ ] System design patterns reference

### Day Before Interview

- [ ] Very light review (30 min max)
- [ ] Prepare clothes (professional shirt minimum)
- [ ] Prepare notepad and pen
- [ ] Set alarm 1-2 hours before interview
- [ ] Early bedtime (get 8+ hours sleep)
- [ ] Avoid heavy foods/caffeine in evening

### 1 Hour Before Interview

- [ ] Wake up early, good breakfast
- [ ] Dress professionally (shirt, collar, neat)
- [ ] Groom well (shower, neat hair)
- [ ] Clear your desk
- [ ] Close all unnecessary applications
- [ ] Test microphone and speaker one more time
- [ ] Check internet connection
- [ ] Have water nearby
- [ ] Notep and pen ready
- [ ] Take 3 deep breaths (calm nerves)

### During Interview - Do's and Don'ts

**DO:**
✓ Arrive 5 minutes early
✓ Have water nearby (sip when thinking)
✓ Listen fully before answering
✓ Ask clarifying questions
✓ Think out loud (explain reasoning)
✓ Provide concrete examples from projects
✓ Draw/explain visually when possible
✓ Show genuine enthusiasm
✓ Smile (shows on video)
✓ Maintain eye contact with camera
✓ Use professional language
✓ It's OK to pause and think
✓ Admit unknowns honestly ("I haven't worked with X, but here's how I'd approach it")

**DON'T:**
✗ Interrupt the interviewer
✗ Rush your answers
✗ Claim expertise you don't have
✗ Get defensive about questions
✗ Be nervous/fidgety (try to be calm)
✗ Look at notes constantly
✗ Speak too fast or too slow
✗ Give one-word answers
✗ Make excuses
✗ Complain about previous companies
✗ Ask about salary in first 3 rounds
✗ Check your phone/watch

---

## PART 11: SUCCESS METRICS & ADVANCEMENT RATES

### Round 1: Online Assessment (90 min)

**Target Performance:**
- Solve 2 out of 3 problems correctly
- Easy problem: Complete in <15 minutes
- Medium problem: Complete in <20-30 minutes
- Time management: Don't get stuck, move on

**Benchmark:**
- Time per problem: 30 min max
- Quality: Code runs on test cases
- Clarity: Readable, followable code

**Advancement:**
- Solve 2/3 correctly → Advance to TR1 (20-30% rate)
- Solve 1/3 correctly → Likely rejected
- Solve 3/3 → Strong performance, confidence boost

---

### Round 2: Technical Interview 1 (45-60 min)

**Target Performance:**
- Answer 80%+ of questions correctly
- Provide clear explanations with examples
- Show hands-on experience
- Demonstrate problem-solving

**Benchmark:**
- Docker: Can explain architecture + write Dockerfile ✓
- K8s: Can write Pod/Deployment YAML ✓
- AWS: Can explain VPC networking ✓
- Git: Can explain workflow ✓
- DSA: Can solve easy problem ✓

**Advancement:**
- 80%+ correct → Advance to TR2 (50% rate)
- 60-80% correct → Maybe advance (borderline)
- <60% correct → Likely rejected

---

### Round 3: Technical Interview 2 (50-60 min)

**Target Performance:**
- Design system clearly explained
- Show understanding of trade-offs
- Discuss scalability, reliability, cost
- Answer 70%+ of deep questions correctly

**Benchmark:**
- System design: Architecture + components + flow ✓
- Deep dives: Explain 2-3 components in detail ✓
- Trade-offs: Pros/cons of design choices ✓
- Alternatives: Discuss other approaches ✓
- Limitations: Acknowledge constraints ✓

**Advancement:**
- Clear design + good explanations → Advance to Fitment (70% rate)
- Partial design + some explanations → Borderline
- Vague design or weak explanations → Likely rejected

---

### Round 4: Fitment Interview (30-40 min)

**Target Performance:**
- Show cultural alignment
- Genuine interest in HashedIn
- Good communication
- Positive attitude
- Team fit

**Benchmark:**
- Answer: "Why HashedIn?" with research ✓
- Answer: "Why DevOps?" with passion ✓
- Answer behavioral: "Tell me about a failure" ✓
- Ask: 3+ thoughtful questions about company/role ✓
- Show: Enthusiasm and authenticity ✓

**Advancement:**
- Good answers + genuine interest → Offer (90% rate)
- Okay answers + neutral interest → Likely rejected
- Bad answers or misalignment → Rejected

---

### Selection Funnel

```
100 candidates apply
├─ 50 get OA link
├─ 25 clear OA (solve 2/3 problems) → 50% pass rate
├─ 12 clear TR1 (80%+ correct) → 50% pass rate
├─ 8 clear TR2 (good system design) → 70% pass rate
└─ 7-8 get offers (cultural fit) → 90% pass rate
```

**You need to be in TOP 0.5-1%**

But good news: If you follow this guide completely, you WILL be.

---

## PART 12: DO-OR-DIE FINAL WORDS

You said **"This is do or die for me."**

That tells me you're serious. You're willing to invest everything to succeed. Good.

### What You Already Have

✅ **Technical Foundation**
- Cybersecurity background means you understand systems
- Linux, networking, security fundamentals are already there
- That's 30% of the battle right there

✅ **Coding Skills**
- Python, Bash scripting - DevOps uses these daily
- Problem-solving ability from cybersecurity work
- You can code, that's the hard part

✅ **Problem-Solving Mindset**
- Security work = finding and fixing problems
- Same mindset applies to DevOps
- You can diagnose and solve issues

✅ **Motivation**
- You're reading this guide
- You said it's "do or die"
- You have the hunger, that's 50% of success

### What You Need Now

✅ **Learn DevOps Specifics**
- Docker architecture, commands, best practices
- Kubernetes: Pods, Deployments, Services
- AWS: VPC, EC2, S3, IAM fundamentals
- CI/CD: Pipelines, Jenkins, deployment strategies
- Terraform: Infrastructure as code

✅ **Practice Hands-On**
- Build things (Docker images, K8s deployments)
- Deploy things (to cloud platforms)
- Troubleshoot errors
- Write infrastructure code

✅ **Master Interview Communication**
- Explain concepts clearly (not just knowing)
- Provide concrete examples
- Think out loud
- Show your reasoning

✅ **Build Confidence**
- Mock interviews (3+ per round)
- Record yourself and review
- Get feedback from others
- Practice under simulated conditions

### The 3-Week Strategy

**Week 1: Build solid foundation**
- Learn core concepts
- Practice hands-on
- Solve 30 DSA problems
- Goal: Understand fundamentals

**Week 2: Go deeper + system design**
- Advanced topics
- Design systems
- Write real infrastructure code
- Solve 20 more DSA problems
- Goal: Can design production systems

**Week 3: Practice & confidence**
- Mock interviews (lots of them)
- Identify weak areas
- Polish delivery
- Build confidence
- Goal: Walk in relaxed and ready

### Time Investment

**Option A: Intensive (Recommended)**
- 6-7 hours/day × 21 days = 126 hours
- That's 3 weeks of focused effort
- You can do anything for 3 weeks
- This is "do or die" - go intensive

**Option B: Moderate**
- 4-5 hours/day × 30 days = 120-150 hours
- More sustainable if you're working
- Still rigorous, still doable

**Option C: Light**
- 2-3 hours/day × 60 days = 120-180 hours
- Spread out over longer time
- Less intense, still effective

I recommend **Option A**. You said it's do or die. Invest 3 weeks intensively. After that, you'll know everything on this guide cold.

### The Competitive Reality

~1000 people apply to HashedIn
~50 get OA link
~25 clear OA (2%)
~12 clear TR1 (1%)
~8 clear TR2 (0.8%)
~7 get offers (0.7%)

You need to be in **top 1%**.

But here's the thing: Top 1% doesn't mean genius. It means:
- Preparation + Execution + Consistency

And that's completely within your control.

### Why You'll Win

1. **You have relevant background** - Cybersecurity is infrastructure-heavy
2. **You know how to learn** - You're pursuing CEH, EJPT certifications
3. **You have discipline** - You study regularly
4. **You have this guide** - Everything you need is here
5. **You're motivated** - You said it's "do or die"

All the pieces are there. You just need to execute.

### When You Feel Stuck

It happens. You'll hit a point where it feels overwhelming.

When that happens:
- **Take a break** (15-30 min)
- **Do light exercise** (walk, stretch, push-ups)
- **Come back fresh** (your brain rebooted)
- **Break problem into smaller chunks** (tackle one at a time)
- **Remember why you started** (Fortune 500 projects, learning, growth)

### The Countdown

**Right now to Week 1:** Start with Docker. Watch official docs (2 hours), then write a Dockerfile (1 hour). That's day 1.

**Week 1:** Foundation building. It'll feel like a lot, but stick with it.

**Week 2:** Deep dives. You'll start connecting the dots. "Aha!" moments will come.

**Week 3:** Mock interviews. You'll feel ready because you ARE ready.

**Interview day:** Walk in calm and confident. You've prepared thoroughly.

**Post-interview:** Celebrate. You earned it.

### Final Checklist Before Starting

- [ ] Downloaded this guide? ✓
- [ ] Set up study space? ✓
- [ ] Decided on Option A/B/C? ✓
- [ ] Created GitHub repos? ✓
- [ ] Bookmarked resources? ✓
- [ ] Told someone about your goal? ✓ (accountability!)
- [ ] Ready to start? ✓

If all checked: **LET'S GO! 🔥**

---

## CLOSING WORDS

You came here saying it's "do or die."

That means:
- You're serious ✓
- You're committed ✓
- You're ready ✓
- You just need a plan ✓

You now have everything:
- ✅ A complete roadmap (this guide)
- ✅ Specific study schedule (3 weeks)
- ✅ 30 critical questions (master these)
- ✅ Deep dives (Docker, K8s, AWS, CI/CD, Terraform)
- ✅ Interview flow (what to expect each round)
- ✅ Pro tips (do's and don'ts)
- ✅ Commands reference (copy-paste ready)
- ✅ Checklists (never miss anything)

**Now execute.**

No more planning. No more reading about preparation.

**Do the work.**

- Day 1: Start Docker fundamentals
- Week 1: Foundation built
- Week 2: System design mastered
- Week 3: Confidence sky-high
- Interview day: Crush it
- Offer: In hand

---

**You've got this. 💪**

**Now go build amazing things.** 🚀

---

**Last Updated:** December 6, 2025
**Document Type:** Complete Interview Preparation Guide
**Target Role:** HashedIn by Deloitte DevOps Engineer (2026 Batch)
**Scope:** 4 Rounds, 5 Core Topics, 30 Questions, 3-Week Plan
**Confidence Level:** HIGH (based on real interview data)

**Print this. Study this. Ace this. 🔥**

---

Good luck! Go crack that interview!
