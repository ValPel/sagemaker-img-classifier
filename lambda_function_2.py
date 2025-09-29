import json
THRESHOLD = .93

def lambda_handler(event, context):
    
    # Grab the inferences from the event
    inferences = event["body"]["inferences"]

    # Ensure it's parsed (if body came in as a JSON string)
    if isinstance(inferences, str):
        inferences = json.loads(inferences)

    # Take the first element (inner list of probabilities)
    probabilities = inferences[0]
    
    # Check if any values in our inferences are above THRESHOLD
    meets_threshold = max(probabilities) > THRESHOLD
    
    # If our threshold is met, pass our data back out of the
    # Step Function, else, end the Step Function with an error
    if meets_threshold:
        pass
    else:
        raise ValueError("THRESHOLD_CONFIDENCE_NOT_MET")

    return {
        'statusCode': 200,
        'body': json.dumps(event)
    }